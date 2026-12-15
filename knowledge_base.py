"""
Domain model: loads the OWL ontology (edited in Protégé) and exposes it to the tutor.

The ontology is read with owlready2 into lightweight Python objects so that the
tutoring logic does not depend on owlready2 internals. Arbitrary SPARQL queries
over the same file are available through `KnowledgeBase.sparql()`.
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from functools import lru_cache

from owlready2 import World

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OWL = os.path.join(os.path.dirname(HERE), "ontology", "python_its.owl")


@dataclass
class Concept:
    id: str
    label: str
    library: str
    library_label: str
    difficulty: str
    difficulty_value: int
    bloom: str
    description: str
    explanation: str
    example: str
    minutes: int
    mastery_threshold: float
    prerequisites: list[str] = field(default_factory=list)
    related: list[str] = field(default_factory=list)
    exercises: list[str] = field(default_factory=list)


@dataclass
class Exercise:
    id: str
    kind: str                     # "coding" | "mcq"
    label: str
    prompt: str
    concepts: list[str]
    difficulty: str
    difficulty_value: int
    bloom: str
    starter: str = ""
    tests: str = ""
    solution: str = ""
    options: list[str] = field(default_factory=list)
    answer: int | None = None
    hints: list[str] = field(default_factory=list)
    misconceptions: list[str] = field(default_factory=list)


@dataclass
class Misconception:
    id: str
    label: str
    description: str
    pattern: str
    remediation_concepts: list[str]


def _first(values, default=None):
    if isinstance(values, list):
        return values[0] if values else default
    return values if values is not None else default


def _label(ind):
    return _first(ind.label, ind.name)


class KnowledgeBase:
    """Read-only view over the ontology."""

    def __init__(self, owl_path: str = DEFAULT_OWL):
        if not os.path.exists(owl_path):
            raise FileNotFoundError(
                f"{owl_path} not found. Run `python -m its.build_ontology` first.")
        self.owl_path = owl_path
        self.world = World()
        self.onto = self.world.get_ontology("file://" + os.path.abspath(owl_path)).load()
        self.concepts: dict[str, Concept] = {}
        self.exercises: dict[str, Exercise] = {}
        self.misconceptions: dict[str, Misconception] = {}
        self.libraries: dict[str, dict] = {}
        self._load()

    # ------------------------------------------------------------------
    def _load(self):
        o = self.onto
        for lib in o.Library.instances():
            self.libraries[lib.name] = dict(
                label=_label(lib), import_stmt=_first(lib.importStatement, ""),
                doc=_first(lib.documentationURL, ""),
                depends_on=[d.name for d in lib.libraryDependsOn])

        for c in o.Concept.instances():
            lib = _first(c.belongsToLibrary)
            diff = _first(c.hasDifficulty)
            bloom = _first(c.targetsBloomLevel)
            self.concepts[c.name] = Concept(
                id=c.name, label=_label(c),
                library=lib.name if lib else "Unknown",
                library_label=_label(lib) if lib else "Unknown",
                difficulty=diff.name if diff else "Beginner",
                difficulty_value=_first(diff.levelValue, 1) if diff else 1,
                bloom=bloom.name if bloom else "Apply",
                description=_first(c.hasDescription, ""),
                explanation=_first(c.hasExplanation, ""),
                example=_first(c.hasExampleCode, ""),
                minutes=_first(c.estimatedMinutes, 20),
                mastery_threshold=float(_first(c.masteryThreshold, 0.95)),
                prerequisites=sorted(p.name for p in c.hasPrerequisite),
                related=sorted({r.name for r in c.relatedTo} |
                               {r.name for r in o.Concept.instances() if c in r.relatedTo}),
            )

        for m in o.Misconception.instances():
            self.misconceptions[m.name] = Misconception(
                id=m.name, label=_label(m), description=_first(m.hasDescription, ""),
                pattern=_first(m.errorPattern, ""),
                remediation_concepts=[c.name for c in m.remediatedBy])

        for e in o.Exercise.instances():
            kind = "coding" if o.CodingExercise in e.is_a else "mcq"
            diff = _first(e.hasDifficulty)
            bloom = _first(e.targetsBloomLevel)
            hints = sorted(e.hasHint, key=lambda h: _first(h.hintOrder, 0))
            ex = Exercise(
                id=e.name, kind=kind, label=_label(e), prompt=_first(e.hasPrompt, ""),
                concepts=[c.name for c in e.assessesConcept],
                difficulty=diff.name if diff else "Beginner",
                difficulty_value=_first(diff.levelValue, 1) if diff else 1,
                bloom=bloom.name if bloom else "Apply",
                starter=_first(e.hasStarterCode, ""), tests=_first(e.hasTestCode, ""),
                solution=_first(e.hasSolutionCode, ""),
                options=json.loads(_first(e.hasOptions, "[]")),
                answer=_first(e.correctOptionIndex),
                hints=[_first(h.hasHintText, "") for h in hints],
                misconceptions=[m.name for m in e.addressesMisconception],
            )
            self.exercises[ex.id] = ex
            for cid in ex.concepts:
                if cid in self.concepts:
                    self.concepts[cid].exercises.append(ex.id)
        for c in self.concepts.values():
            c.exercises.sort()

    # ------------------------------------------------------------------
    # Graph queries
    # ------------------------------------------------------------------
    def all_prerequisites(self, cid: str) -> set[str]:
        """Transitive closure of hasPrerequisite (what the reasoner infers as dependsOn)."""
        seen, stack = set(), list(self.concepts[cid].prerequisites)
        while stack:
            p = stack.pop()
            if p not in seen:
                seen.add(p)
                stack.extend(self.concepts[p].prerequisites)
        return seen

    def dependents(self, cid: str) -> list[str]:
        return sorted(c.id for c in self.concepts.values() if cid in c.prerequisites)

    @lru_cache(maxsize=None)
    def topological_order(self) -> tuple[str, ...]:
        """A curriculum sequence that respects all prerequisites (Kahn's algorithm).
        Ties are broken by library order, then difficulty."""
        lib_order = {k: i for i, k in enumerate(
            ["CorePython", "NumPy", "Pandas", "Matplotlib", "ScikitLearn"])}
        key = lambda cid: (lib_order.get(self.concepts[cid].library, 9),
                           self.concepts[cid].difficulty_value, cid)
        indeg = {c: len(self.concepts[c].prerequisites) for c in self.concepts}
        ready = sorted([c for c, d in indeg.items() if d == 0], key=key)
        order = []
        while ready:
            c = ready.pop(0)
            order.append(c)
            for d in self.dependents(c):
                indeg[d] -= 1
                if indeg[d] == 0:
                    ready.append(d)
            ready.sort(key=key)
        if len(order) != len(self.concepts):
            raise ValueError("Prerequisite graph has a cycle — fix it in Protégé.")
        return tuple(order)

    def concepts_by_library(self) -> dict[str, list[str]]:
        out: dict[str, list[str]] = {}
        for cid in self.topological_order():
            out.setdefault(self.concepts[cid].library, []).append(cid)
        return out

    def sparql(self, query: str):
        """Run a SPARQL query (owlready2's native engine). Prefix `its:` is pre-declared."""
        prefix = f"PREFIX its: <{self.onto.base_iri}>\n" \
                 "PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\n" \
                 "PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>\n"
        return list(self.world.sparql(prefix + query))

    def validate(self) -> list[str]:
        """Sanity checks useful after editing the ontology in Protégé."""
        problems = []
        try:
            self.topological_order()
        except ValueError as e:
            problems.append(str(e))
        for c in self.concepts.values():
            if not c.exercises:
                problems.append(f"Concept {c.id} has no exercise (isAssessedBy).")
        for e in self.exercises.values():
            if not e.concepts:
                problems.append(f"Exercise {e.id} assesses no concept.")
            if e.kind == "coding" and not e.tests:
                problems.append(f"CodingExercise {e.id} has no hasTestCode.")
            if e.kind == "mcq" and (e.answer is None or not (0 <= e.answer < len(e.options))):
                problems.append(f"MCQ {e.id} has an invalid correctOptionIndex.")
        return problems


@lru_cache(maxsize=4)
def load_kb(owl_path: str = DEFAULT_OWL) -> KnowledgeBase:
    return KnowledgeBase(owl_path)

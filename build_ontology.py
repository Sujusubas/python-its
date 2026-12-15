"""
Generate the Python Data Science ITS domain ontology (OWL 2) from curriculum.py.

    python -m its.build_ontology                # writes ontology/python_its.owl (+ .ttl)
    python -m its.build_ontology --reason       # also runs HermiT (needs Java) to check consistency

The output is plain OWL 2 (RDF/XML) and opens directly in Protégé 5.x.
"""
import argparse
import json
import os
import types

from owlready2 import (
    AllDisjoint, DataProperty, Or, FunctionalProperty, ObjectProperty, SymmetricProperty,
    Thing, TransitiveProperty, get_ontology, sync_reasoner, default_world,
)

from . import curriculum as K

BASE_IRI = "http://www.semanticweb.org/python-its/ontology#"
HERE = os.path.dirname(os.path.abspath(__file__))
ONTO_DIR = os.path.join(os.path.dirname(HERE), "ontology")
DEFAULT_OWL = os.path.join(ONTO_DIR, "python_its.owl")


def build(path=DEFAULT_OWL, reason=False):
    onto = get_ontology(BASE_IRI.rstrip("#"))

    with onto:
        # ------------------------------------------------------------------
        # Class hierarchy (TBox)
        # ------------------------------------------------------------------
        class Concept(Thing):
            comment = ["A unit of domain knowledge the learner must master (knowledge component)."]
        class PythonConcept(Concept): comment = ["Concept of the core Python language."]
        class NumPyConcept(Concept): comment = ["Concept of the NumPy library."]
        class PandasConcept(Concept): comment = ["Concept of the pandas library."]
        class MatplotlibConcept(Concept): comment = ["Concept of the Matplotlib library."]
        class ScikitLearnConcept(Concept): comment = ["Concept of the scikit-learn library."]

        class LearningResource(Thing):
            comment = ["Any instructional object: explanation, example, exercise or hint."]
        class Exercise(LearningResource): comment = ["An assessment item used to update the learner model."]
        class CodingExercise(Exercise): comment = ["Exercise auto-graded by executing learner code against unit tests."]
        class MultipleChoiceQuestion(Exercise): comment = ["Exercise with a fixed set of options and one correct answer."]
        class Hint(LearningResource): comment = ["A graded hint attached to an exercise (ordered by hintOrder)."]

        class Misconception(Thing):
            comment = ["A known bug/misconception (bug library) detected from learner errors."]
        class Library(Thing): comment = ["A Python library (or core Python itself)."]
        class DifficultyLevel(Thing): comment = ["Beginner / Intermediate / Advanced."]
        class BloomLevel(Thing): comment = ["Level of Bloom's revised taxonomy."]
        class Learner(Thing):
            comment = ["A student. Learner individuals can be exported from the student model (optional)."]

        AllDisjoint([Concept, LearningResource, Misconception, Library, DifficultyLevel, BloomLevel, Learner])
        AllDisjoint([CodingExercise, MultipleChoiceQuestion])
        AllDisjoint([Exercise, Hint])
        AllDisjoint([PythonConcept, NumPyConcept, PandasConcept, MatplotlibConcept, ScikitLearnConcept])

        # ------------------------------------------------------------------
        # Object properties
        # ------------------------------------------------------------------
        class dependsOn(Concept >> Concept, TransitiveProperty):
            comment = ["Transitive closure of prerequisite relations (inferred by a reasoner)."]
        class hasPrerequisite(dependsOn):
            domain = [Concept]; range = [Concept]
            comment = ["Direct prerequisite: the object must be mastered before the subject."]
        class isPrerequisiteOf(Concept >> Concept):
            inverse_property = hasPrerequisite
        class relatedTo(Concept >> Concept, SymmetricProperty):
            comment = ["Non-prerequisite association (e.g. NumPy masking <-> pandas filtering)."]
        class belongsToLibrary(Concept >> Library, FunctionalProperty): pass
        class libraryDependsOn(Library >> Library, TransitiveProperty): pass
        class hasDifficulty(ObjectProperty, FunctionalProperty):
            range = [DifficultyLevel]
        class targetsBloomLevel(ObjectProperty, FunctionalProperty):
            range = [BloomLevel]
        class assessesConcept(Exercise >> Concept):
            comment = ["Concept(s) whose mastery is updated when the exercise is attempted."]
        class isAssessedBy(Concept >> Exercise):
            inverse_property = assessesConcept
        class hasHint(Exercise >> Hint): pass
        class addressesMisconception(Exercise >> Misconception):
            comment = ["Misconceptions this exercise is designed to surface."]
        class remediatedBy(Misconception >> Concept):
            comment = ["Concept(s) to review when the misconception is detected."]
        # learner-model properties (used when exporting learners)
        class hasMastered(Learner >> Concept): pass
        class isLearning(Learner >> Concept): pass
        class exhibitsMisconception(Learner >> Misconception): pass

        # ------------------------------------------------------------------
        # Data properties
        # ------------------------------------------------------------------
        def dp(name, domain, rng=str, functional=True, doc=None):
            bases = (DataProperty, FunctionalProperty) if functional else (DataProperty,)
            p = types.new_class(name, bases)
            if isinstance(domain, list):  # several classes -> union domain (a list would mean intersection)
                domain = domain[0] if len(domain) == 1 else Or(domain)
            p.domain = [domain]
            p.range = [rng]
            if doc:
                p.comment = [doc]
            return p

        dp("hasDescription", [Concept, Misconception])
        dp("hasExplanation", Concept, doc="Mini-lesson text shown before practice.")
        dp("hasExampleCode", Concept)
        dp("estimatedMinutes", Concept, int)
        dp("levelValue", [DifficultyLevel, BloomLevel], int)
        dp("importStatement", Library)
        dp("documentationURL", Library)
        dp("libraryVersion", Library)
        dp("hasPrompt", Exercise)
        dp("hasStarterCode", CodingExercise)
        dp("hasTestCode", CodingExercise, doc="Python assert statements appended to the learner code.")
        dp("hasSolutionCode", Exercise)
        dp("hasOptions", MultipleChoiceQuestion, doc="JSON array of option strings.")
        dp("correctOptionIndex", MultipleChoiceQuestion, int)
        dp("hasHintText", Hint)
        dp("hintOrder", Hint, int)
        dp("errorPattern", Misconception, doc="Regular expression matched against grader error output.")
        dp("masteryThreshold", Concept, float, doc="P(known) above which the concept counts as mastered.")

        # Restrictions (necessary conditions)
        Exercise.is_a.append(assessesConcept.some(Concept))
        Concept.is_a.append(belongsToLibrary.exactly(1, Library))
        CodingExercise.is_a.append(onto.hasTestCode.some(str))
        Misconception.is_a.append(remediatedBy.some(Concept))

        # ------------------------------------------------------------------
        # Individuals (ABox)
        # ------------------------------------------------------------------
        diffs = {}
        for name, val in K.DIFFICULTY.items():
            d = DifficultyLevel(name); d.levelValue = val; d.label = [name]
            diffs[name] = d
        blooms = {}
        for name, val in K.BLOOM.items():
            b = BloomLevel(name); b.levelValue = val; b.label = [name]
            blooms[name] = b

        libs = {}
        for lid, info in K.LIBRARIES.items():
            lib = Library(lid)
            lib.label = [info["label"]]
            lib.importStatement = info["import_name"]
            lib.documentationURL = info["doc"]
            lib.libraryVersion = info["version"]
            libs[lid] = lib
        for lid, deps in K.LIBRARY_DEPENDS.items():
            libs[lid].libraryDependsOn = [libs[d] for d in deps]

        # Defined classes (equivalences) -> reasoner can classify individuals
        for lid, cls_name in K.LIB_CLASS.items():
            cls = onto[cls_name]
            cls.equivalent_to.append(Concept & belongsToLibrary.value(libs[lid]))
        for dname in K.DIFFICULTY:
            c = types.new_class(f"{dname}Concept", (Concept,))
            c.equivalent_to.append(Concept & hasDifficulty.value(diffs[dname]))
            c.comment = [f"Defined class: concepts of {dname} difficulty."]
        class FoundationalConcept(Concept):
            comment = ["Defined class: a concept that is a prerequisite of some other concept."]
            equivalent_to = [Concept & isPrerequisiteOf.some(Concept)]
        class PandasDependentConcept(Concept):
            comment = ["Defined class: concepts that (transitively) depend on a pandas concept."]
            equivalent_to = [Concept & dependsOn.some(PandasConcept)]

        concepts = {}
        for cid, c in K.CONCEPTS.items():
            ind = onto[K.LIB_CLASS[c["library"]]](cid)
            ind.label = [c["label"]]
            ind.hasDescription = c["description"]
            ind.hasExplanation = c["explanation"]
            ind.hasExampleCode = c["example"]
            ind.estimatedMinutes = c["minutes"]
            ind.belongsToLibrary = libs[c["library"]]
            ind.hasDifficulty = diffs[c["difficulty"]]
            ind.targetsBloomLevel = blooms[c["bloom"]]
            ind.masteryThreshold = 0.95
            concepts[cid] = ind
        for cid, c in K.CONCEPTS.items():
            for p in c["prereqs"]:
                if p not in concepts:
                    raise ValueError(f"{cid}: unknown prerequisite {p}")
                concepts[cid].hasPrerequisite.append(concepts[p])
        for a, b in K.RELATED:
            concepts[a].relatedTo.append(concepts[b])

        miscs = {}
        for mid, m in K.MISCONCEPTIONS.items():
            ind = Misconception(mid)
            ind.label = [m["label"]]
            ind.hasDescription = m["description"]
            ind.errorPattern = m["pattern"]
            ind.remediatedBy = [concepts[c] for c in m["concepts"]]
            miscs[mid] = ind

        for eid, e in K.EXERCISES.items():
            cls = CodingExercise if e["kind"] == "coding" else MultipleChoiceQuestion
            ex = cls(eid)
            ex.label = [f"{K.CONCEPTS[e['concept']]['label']} – {eid.rsplit('_', 1)[-1]}"]
            ex.hasPrompt = e["prompt"]
            ex.assessesConcept = [concepts[e["concept"]]] + [concepts[c] for c in e["extra_concepts"]]
            ex.hasDifficulty = diffs[e["difficulty"]]
            ex.targetsBloomLevel = blooms[e["bloom"]]
            if e["solution"]:
                ex.hasSolutionCode = e["solution"]
            if e["kind"] == "coding":
                ex.hasStarterCode = e["starter"]
                ex.hasTestCode = e["tests"]
            else:
                ex.hasOptions = json.dumps(e["options"])
                ex.correctOptionIndex = e["answer"]
            for i, text in enumerate(e["hints"], 1):
                h = Hint(f"{eid}_Hint{i}")
                h.hasHintText = text
                h.hintOrder = i
                ex.hasHint.append(h)
            ex.addressesMisconception = [miscs[m] for m in e["misconceptions"]]

    onto.metadata.comment.append(
        "Domain + pedagogical ontology for an Intelligent Tutoring System teaching Python, "
        "NumPy, pandas, Matplotlib and scikit-learn to undergraduate students.")
    onto.metadata.versionInfo.append("1.0")

    os.makedirs(os.path.dirname(path), exist_ok=True)
    onto.save(file=path, format="rdfxml")
    try:  # optional Turtle copy for reading / git diffs
        import rdflib
        g = rdflib.Graph().parse(path, format="xml")
        g.bind("its", BASE_IRI)
        g.serialize(os.path.splitext(path)[0] + ".ttl", format="turtle")
    except ImportError:
        pass

    if reason:  # run AFTER saving so the file only holds asserted axioms
        with onto:
            sync_reasoner(infer_property_values=False, debug=0)
        print("HermiT: ontology is consistent.")
        print("  inferred FoundationalConcept:", len(list(onto.FoundationalConcept.instances())))
        print("  inferred PandasDependentConcept:",
              sorted(i.name for i in onto.PandasDependentConcept.instances()))
    return onto


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=DEFAULT_OWL)
    ap.add_argument("--reason", action="store_true", help="check consistency with HermiT (needs Java)")
    a = ap.parse_args()
    onto = build(a.out, a.reason)
    print(f"Wrote {a.out}: {len(list(onto.classes()))} classes, "
          f"{len(list(onto.object_properties()))} object properties, "
          f"{len(list(onto.data_properties()))} data properties, "
          f"{len(list(onto.individuals()))} individuals")


if __name__ == "__main__":
    main()

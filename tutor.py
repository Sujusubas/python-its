"""
Pedagogical module + public facade of the ITS.

    kb (ontology)  --->  Tutor  <--->  StudentModel (BKT, SQLite)
                           |
                     grader + feedback

Instructional strategy
----------------------
1. Concept states come from the learner model and the ontology's prerequisite graph:
   MASTERED  P(known) >= masteryThreshold, or every exercise of the concept solved
             with P(known) >= 0.6 (item pool exhausted)
   READY     not mastered, all hasPrerequisite concepts mastered
   LOCKED    some prerequisite not mastered
2. Goal-directed sequencing: if the learner sets a goal (a library or concept), only
   the goal and its transitive prerequisites (dependsOn) are scheduled.
3. Next concept = READY concept, preferring (a) concepts flagged for remediation by a
   detected misconception, (b) concepts already in progress, (c) curriculum order.
4. Next exercise = unsolved exercise of that concept whose difficulty best matches the
   learner's current P(known) (easier/MCQ items first when P(known) is low).
5. Feedback: graded hints from the ontology, misconception diagnosis, remediation links.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from . import feedback as fb
from . import grader
from .knowledge_base import KnowledgeBase, load_kb
from .student_model import StudentModel

MASTERED, READY, LOCKED = "mastered", "ready", "locked"
POOL_EXHAUSTED_MIN_P = 0.6


@dataclass
class Recommendation:
    concept: str | None
    exercise: str | None
    reason: str


@dataclass
class SubmissionFeedback:
    correct: bool
    messages: list[str]
    error: str
    stdout: str
    misconceptions: list[str]
    mastery_changes: dict = field(default_factory=dict)    # concept -> (before, after)
    newly_mastered: list[str] = field(default_factory=list)
    solution: str | None = None


class Tutor:
    def __init__(self, kb: KnowledgeBase | None = None, model: StudentModel | None = None):
        self.kb = kb or load_kb()
        self.model = model or StudentModel()

    # ------------------------------------------------------------------
    # Learner state
    # ------------------------------------------------------------------
    def login(self, name: str) -> int:
        return self.model.get_or_create_learner(name)

    def is_mastered(self, lid: int, cid: str, solved: set[str] | None = None) -> bool:
        c = self.kb.concepts[cid]
        p = self.model.p_known(lid, cid)
        if p >= c.mastery_threshold:
            return True
        solved = self.model.solved_exercises(lid) if solved is None else solved
        return bool(c.exercises) and p >= POOL_EXHAUSTED_MIN_P and all(e in solved for e in c.exercises)

    def concept_states(self, lid: int) -> dict[str, str]:
        solved = self.model.solved_exercises(lid)
        mastered = {c for c in self.kb.concepts if self.is_mastered(lid, c, solved)}
        states = {}
        for cid, c in self.kb.concepts.items():
            if cid in mastered:
                states[cid] = MASTERED
            elif all(p in mastered for p in c.prerequisites):
                states[cid] = READY
            else:
                states[cid] = LOCKED
        return states

    def goal_concepts(self, lid: int) -> list[str]:
        """Concepts in scope for the learner's goal, in curriculum order."""
        goal = self.model.get_goal(lid)
        order = list(self.kb.topological_order())
        if not goal:
            return order
        if goal in self.kb.libraries:
            targets = [c for c in order if self.kb.concepts[c].library == goal]
        elif goal in self.kb.concepts:
            targets = [goal]
        else:
            return order
        scope = set(targets)
        for t in targets:
            scope |= self.kb.all_prerequisites(t)
        return [c for c in order if c in scope]

    def set_goal(self, lid: int, goal: str):
        if goal and goal not in self.kb.libraries and goal not in self.kb.concepts:
            raise ValueError(f"Unknown goal {goal!r}. Use a library ({', '.join(self.kb.libraries)}) or concept id.")
        self.model.set_goal(lid, goal)

    def placement(self, lid: int, known_libraries: dict[str, float]):
        """Self-reported prior knowledge, e.g. {'CorePython': 0.8} sets P(L0) for that library."""
        for cid, c in self.kb.concepts.items():
            if c.library in known_libraries:
                self.model.set_p_known(lid, cid, float(known_libraries[c.library]))

    # ------------------------------------------------------------------
    # Sequencing
    # ------------------------------------------------------------------
    def remediation_targets(self, lid: int) -> list[str]:
        out = []
        for m in self.model.active_misconceptions(lid):
            mc = self.kb.misconceptions.get(m["misconception"])
            if mc:
                out.extend(c for c in mc.remediation_concepts if c not in out)
        return out

    def recommend(self, lid: int) -> Recommendation:
        states = self.concept_states(lid)
        scope = self.goal_concepts(lid)
        ready = [c for c in scope if states[c] == READY]
        if not ready:
            if all(states[c] == MASTERED for c in scope):
                return Recommendation(None, None, "Congratulations! You have mastered every concept in your goal.")
            return Recommendation(None, None, "No concept is ready yet; check the prerequisite graph.")

        knowledge = self.model.knowledge(lid)
        remediation = [c for c in self.remediation_targets(lid) if c in ready]
        in_progress = [c for c in ready if knowledge.get(c, {}).get("attempts", 0) > 0]
        if remediation:
            cid, reason = remediation[0], "Review suggested because of a misconception detected in your recent work."
        elif in_progress:
            cid, reason = in_progress[0], "Continue practising this concept until it is mastered."
        else:
            cid = ready[0]
            prereqs = ", ".join(self.kb.concepts[p].label for p in self.kb.concepts[cid].prerequisites)
            reason = "Next concept in your learning path" + (f" (you have mastered: {prereqs})." if prereqs else ".")
        return Recommendation(cid, self.pick_exercise(lid, cid), reason)

    def pick_exercise(self, lid: int, cid: str) -> str | None:
        ex_ids = self.kb.concepts[cid].exercises
        if not ex_ids:
            return None
        solved = self.model.solved_exercises(lid)
        counts = self.model.exercise_attempt_counts(lid)
        p = self.model.p_known(lid, cid)
        target = 1 + 2 * p                       # desired difficulty on the 1..3 scale

        def score(eid):
            e = self.kb.exercises[eid]
            s = abs(e.difficulty_value - target)
            if e.kind == "mcq" and p > 0.5:
                s += 0.5                         # prefer coding once the basics are there
            if e.kind == "mcq" and p <= 0.5:
                s -= 0.25                        # warm-up with a quick concept check
            return s + 0.1 * counts.get(eid, 0)

        unsolved = [e for e in ex_ids if e not in solved]
        pool = unsolved or ex_ids
        return min(pool, key=score)

    # ------------------------------------------------------------------
    # Interaction
    # ------------------------------------------------------------------
    def lesson(self, cid: str) -> dict:
        c = self.kb.concepts[cid]
        return dict(id=c.id, title=c.label, library=c.library_label, difficulty=c.difficulty,
                    description=c.description, explanation=c.explanation, example=c.example,
                    prerequisites=[self.kb.concepts[p].label for p in c.prerequisites],
                    related=[self.kb.concepts[r].label for r in c.related],
                    doc=self.kb.libraries.get(c.library, {}).get("doc", ""))

    def hint(self, exercise_id: str, level: int) -> str | None:
        """level starts at 1. Returns None when no more hints are available."""
        hints = self.kb.exercises[exercise_id].hints
        return hints[level - 1] if 1 <= level <= len(hints) else None

    def submit(self, lid: int, exercise_id: str, submission, hints_used: int = 0) -> SubmissionFeedback:
        ex = self.kb.exercises[exercise_id]
        before = {c: self.is_mastered(lid, c) for c in ex.concepts}
        result = grader.grade(ex, submission)
        diag = fb.diagnose(result, ex, self.kb)
        changes = self.model.record_attempt(lid, ex, result.passed, hints_used, result.stage,
                                            result.error_type, diag.ids, submission)
        if result.passed and ex.misconceptions:
            self.model.resolve_misconceptions_for(lid, ex.misconceptions)
        newly = [c for c in ex.concepts if not before[c] and self.is_mastered(lid, c)]
        msgs = fb.format_feedback(result, diag, self.kb)
        for c in newly:
            msgs.append(f"You have mastered '{self.kb.concepts[c].label}'!")
        n_wrong = sum(1 for a in self.model.history(lid, 50) if a["exercise"] == ex.id and not a["correct"])
        show_solution = (not result.passed) and n_wrong >= 3 and bool(ex.solution)
        if show_solution:
            msgs.append("You have tried this 3 times; a worked solution is shown below. Study it, then try the next exercise.")
        return SubmissionFeedback(result.passed, msgs, result.error, result.stdout, diag.ids, changes, newly,
                                  ex.solution if show_solution else None)

    # ------------------------------------------------------------------
    # Reporting / ontology export
    # ------------------------------------------------------------------
    def progress(self, lid: int) -> dict:
        states = self.concept_states(lid)
        by_lib = {}
        for lib, cids in self.kb.concepts_by_library().items():
            by_lib[lib] = dict(
                label=self.kb.libraries[lib]["label"],
                mastered=sum(states[c] == MASTERED for c in cids), total=len(cids),
                concepts=[dict(id=c, label=self.kb.concepts[c].label, state=states[c],
                               p_known=round(self.model.p_known(lid, c), 3)) for c in cids])
        return by_lib

    def export_learner_to_owl(self, lid: int, out_path: str):
        """Write the ontology plus a Learner individual (hasMastered / isLearning /
        exhibitsMisconception) so learner models can be inspected or queried in Protégé."""
        import re
        onto = KnowledgeBase(self.kb.owl_path).onto     # fresh copy: keep the tutor's KB untouched
        states = self.concept_states(lid)
        name = "Learner_" + re.sub(r"\W+", "_", self.model.learner_name(lid))
        with onto:
            learner = onto.Learner(name)
            learner.hasMastered = [onto[c] for c, s in states.items() if s == MASTERED]
            learner.isLearning = [onto[c] for c, s in states.items()
                                  if s == READY and self.model.knowledge(lid).get(c)]
            learner.exhibitsMisconception = [onto[m["misconception"]] for m in self.model.active_misconceptions(lid)
                                             if onto[m["misconception"]] is not None]
        onto.save(file=out_path, format="rdfxml")
        return out_path

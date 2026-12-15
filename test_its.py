import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from its.build_ontology import DEFAULT_OWL, build          # noqa: E402
from its.knowledge_base import KnowledgeBase               # noqa: E402
from its.student_model import StudentModel, bkt_update     # noqa: E402
from its.tutor import Tutor, MASTERED, READY, LOCKED       # noqa: E402
from its import grader                                     # noqa: E402


@pytest.fixture(scope="session")
def kb():
    if not os.path.exists(DEFAULT_OWL):
        build()
    return KnowledgeBase(DEFAULT_OWL)


@pytest.fixture
def tutor(kb):
    return Tutor(kb, StudentModel(":memory:"))


# ---------------- ontology ----------------
def test_ontology_is_valid(kb):
    assert kb.validate() == []
    assert len(kb.concepts) >= 50 and len(kb.exercises) >= 60
    assert set(kb.libraries) == {"CorePython", "NumPy", "Pandas", "Matplotlib", "ScikitLearn"}


def test_topological_order_respects_prerequisites(kb):
    order = kb.topological_order()
    pos = {c: i for i, c in enumerate(order)}
    for c in kb.concepts.values():
        for p in c.prerequisites:
            assert pos[p] < pos[c.id], (p, c.id)


def test_transitive_prerequisites(kb):
    deps = kb.all_prerequisites("Sk_GridSearch")
    assert "Py_Variables" in deps and "Np_Broadcasting" in deps


def test_sparql(kb):
    rows = kb.sparql("SELECT ?c WHERE { ?c its:belongsToLibrary its:NumPy . }")
    assert len(rows) == sum(c.library == "NumPy" for c in kb.concepts.values())


# ---------------- grader ----------------
@pytest.mark.slow
def test_every_reference_solution_passes_and_starter_fails(kb):
    for e in kb.exercises.values():
        if e.kind == "coding":
            r = grader.grade(e, e.solution)
            assert r.passed, (e.id, r.error)
            assert not grader.grade(e, e.starter).passed, e.id
        else:
            assert grader.grade(e, e.answer).passed


def test_grader_stages():
    assert grader.run_code("x = 1", "assert x == 1").passed
    r = grader.run_code("x = 1", "assert x == 2, 'x should be 2'")
    assert r.stage == "test" and "x should be 2" in r.error
    r = grader.run_code("x = [1][5]", "")
    assert r.stage == "student" and r.error_type == "IndexError"
    r = grader.run_code("while True: pass", "", timeout=2)
    assert r.stage == "timeout"


# ---------------- feedback ----------------
def test_misconception_detection(tutor):
    lid = tutor.login("mc")
    fb = tutor.submit(lid, "Ex_Pd_Filtering_1",
                      "import pandas as pd\n"
                      "df = pd.DataFrame({'name': list('ABCDE'), 'dept': ['CS','EE','CS','CS','EE'], 'score': [85, 90, 70, 95, 60]})\n"
                      "high_cs = df[(df['dept'] == 'CS') and (df['score'] > 80)]")
    assert not fb.correct and "MC_AndOrArrays" in fb.misconceptions
    assert "Np_BooleanMask" in tutor.remediation_targets(lid)

    fb = tutor.submit(lid, "Ex_Sk_Workflow_2",
                      "import numpy as np\nfrom sklearn.linear_model import LinearRegression\n"
                      "x = np.array([1,2,3,4,5]); y = np.array([3,5,7,9,11])\n"
                      "model = LinearRegression().fit(x, y)\npred = model.predict([[10]])[0]")
    assert "MC_1DFeatures" in fb.misconceptions


# ---------------- student model ----------------
def test_bkt():
    p = 0.1
    up = bkt_update(p, True)
    down = bkt_update(p, False)
    assert up > p and down < up
    assert bkt_update(p, True, hints_used=2) < up       # hints reduce credit
    assert bkt_update(p, True, "mcq") < up              # MCQs can be guessed


# ---------------- tutor ----------------
def test_new_learner_starts_with_basics(tutor):
    lid = tutor.login("new")
    rec = tutor.recommend(lid)
    assert rec.concept == "Py_Variables"
    states = tutor.concept_states(lid)
    assert states["Py_Variables"] == READY and states["Sk_Pipeline"] == LOCKED


def test_solving_exercises_masters_concept_and_unlocks(tutor, kb):
    lid = tutor.login("solver")
    for eid in kb.concepts["Py_Variables"].exercises:
        e = kb.exercises[eid]
        tutor.submit(lid, eid, e.solution if e.kind == "coding" else e.answer)
    states = tutor.concept_states(lid)
    assert states["Py_Variables"] == MASTERED
    assert states["Py_Operators"] == READY


def test_goal_scoping(tutor, kb):
    lid = tutor.login("goal")
    tutor.set_goal(lid, "Matplotlib")
    scope = tutor.goal_concepts(lid)
    assert "Plt_Basics" in scope and "Np_ArrayCreation" in scope
    assert not any(c.startswith("Sk_") for c in scope)


def test_full_curriculum_walkthrough(tutor, kb):
    """A perfect student following the tutor's recommendations finishes everything."""
    lid = tutor.login("perfect")
    tutor.set_goal(lid, "Pandas")
    for _ in range(200):
        rec = tutor.recommend(lid)
        if rec.exercise is None:
            break
        e = kb.exercises[rec.exercise]
        if e.kind == "mcq":
            tutor.submit(lid, e.id, e.answer)
        else:  # skip running code for speed: record a correct attempt directly
            tutor.model.record_attempt(lid, e, True, 0, "passed", "", [], "")
    states = tutor.concept_states(lid)
    assert all(states[c] == MASTERED for c in tutor.goal_concepts(lid))


def test_export_learner(tutor, tmp_path):
    lid = tutor.login("export me")
    tutor.submit(lid, "Ex_Py_Variables_1", 1)
    out = tutor.export_learner_to_owl(lid, str(tmp_path / "learners.owl"))
    k2 = KnowledgeBase(out)
    learner = k2.onto.Learner_export_me
    assert learner is not None


# ---------------- web ----------------
def test_web_flow(kb):
    from its.web import app as webapp
    webapp._tutor = Tutor(kb, StudentModel(":memory:"))
    c = webapp.app.test_client()
    assert c.get("/").status_code == 200
    assert c.post("/", data={"name": "web"}).status_code == 302
    assert b"Recommended next" in c.get("/dashboard").data
    r = c.get("/learn")
    assert r.status_code == 302 and "/exercise/" in r.headers["Location"]
    assert c.get(r.headers["Location"]).status_code == 200
    assert c.get("/map").status_code == 200
    assert c.get("/concept/Np_Broadcasting").status_code == 200
    d = c.post("/api/submit", json={"exercise": "Ex_Py_Variables_1", "submission": 1}).get_json()
    assert d["correct"] is True
    d = c.post("/api/hint", json={"exercise": "Ex_Py_Lists_1", "level": 1}).get_json()
    assert d["hint"]

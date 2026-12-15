# PyDS Tutor: an ontology-based Intelligent Tutoring System for Python data science

## Streamlit study demo

Install dependencies with `python -m pip install -r requirements.txt` and run `python -m streamlit run streamlit_app.py` from this folder. Deploy the root streamlit_app.py on Streamlit Community Cloud using Python 3.12. The demo reads ontology/python_its.owl directly. Quiz scores are session-only. Coding exercises show prompts, hints and solutions. Keep code execution, learner records and the adaptive Flask tutor local for trusted users. The original project documentation follows.

An Intelligent Tutoring System (ITS) for undergraduate students that teaches **core Python, NumPy, pandas,
Matplotlib and scikit-learn**. The domain and pedagogical knowledge lives in an **OWL 2 ontology** that you can
open, inspect, reason over and edit in **Protégé**. The Python code loads that ontology at runtime, so a change
you save in Protégé (a new concept, exercise, hint or misconception) appears in the tutor without code changes.

| | |
|---|---|
| Concepts (knowledge components) | 55 (Python 15, NumPy 10, pandas 11, Matplotlib 7, scikit-learn 12) |
| Exercises | 63 (53 auto-graded coding exercises with unit tests, 10 multiple-choice questions) |
| Hints | 1–2 graded hints per exercise |
| Misconceptions (bug library) | 17, each with an error-pattern regex and the concepts to review |
| OWL | 21 classes, 16 object properties, 18 data properties, 267 individuals. HermiT reports it consistent |

## 1. Architecture

The design follows the classic four-component ITS architecture:

```
                ┌──────────────────────────── Domain model ───────────────────────────┐
  Protégé  ⇄   │ ontology/python_its.owl  (OWL 2, RDF/XML)                            │
                │ Concepts · prerequisites · exercises · hints · misconceptions        │
                └──────────────┬──────────────────────────────────────────────────────┘
                               │ owlready2  (its/knowledge_base.py, + SPARQL)
                               ▼
  Student model ─────────►  Tutoring model  ◄──────── Assessment / diagnosis
  its/student_model.py      its/tutor.py              its/grader.py   (runs code + tests)
  Bayesian Knowledge        prerequisite-aware        its/feedback.py (misconception matching)
  Tracing, SQLite           sequencing, hints,
                            remediation, solutions
                               │
                               ▼
                 Interface: its/web/app.py (Flask)  ·  its/cli.py (terminal)
```

| File | Role |
|---|---|
| `its/curriculum.py` | **Seed content** used only to generate the first ontology. |
| `its/build_ontology.py` | Builds `ontology/python_its.owl` (+ `.ttl`) with owlready2. `--reason` runs HermiT. |
| `its/knowledge_base.py` | Loads the OWL file into Python objects. Prerequisite closure, curriculum order, SPARQL, validation. |
| `its/student_model.py` | BKT mastery per concept, attempt log, misconception history (SQLite in `data/learners.db`). |
| `its/grader.py` | Runs learner code in a separate, time- and memory-limited process, then the exercise's `assert` tests. |
| `its/feedback.py` | Matches error output against `Misconception.errorPattern`, then builds the feedback text. |
| `its/tutor.py` | Pedagogical module: concept states, goal-directed path, next concept and exercise, hints, solutions, export of learners to OWL. |
| `its/web/` | Flask web UI: dashboard, lesson and exercise pages, concept map (Mermaid). |
| `its/cli.py` | Terminal UI plus admin tools (`--validate`, `--sparql`, `--path`). |
| `tests/test_its.py` | 14 pytest tests, including one that runs all 63 reference solutions against their tests. |

## 2. Quick start

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python -m its.build_ontology --reason    # (re)generate the ontology; --reason needs Java for HermiT
python -m its.cli --validate             # sanity-check the ontology
python -m its.web.app                    # open http://127.0.0.1:5000
# or, in the terminal:
python -m its.cli --name asha --goal Pandas
pytest -q                                # run the tests (about 30 s)
```

> **Important:** `build_ontology` **overwrites** `ontology/python_its.owl` from `curriculum.py`.
> Once you start editing the ontology in Protégé, treat the `.owl` file as the source of truth and stop
> re-running the builder (or keep a copy).

## 3. The ontology

Namespace: `http://www.semanticweb.org/python-its/ontology#` (prefix `its:`)

### Classes
```
Thing
├── Concept                         (knowledge component)
│   ├── PythonConcept ≡ Concept ⊓ ∃belongsToLibrary.{CorePython}
│   ├── NumPyConcept, PandasConcept, MatplotlibConcept, ScikitLearnConcept   (defined the same way)
│   ├── BeginnerConcept ≡ Concept ⊓ ∃hasDifficulty.{Beginner}   (+ Intermediate/Advanced)
│   ├── FoundationalConcept ≡ Concept ⊓ ∃isPrerequisiteOf.Concept
│   └── PandasDependentConcept ≡ Concept ⊓ ∃dependsOn.PandasConcept
├── LearningResource
│   ├── Exercise ⊑ ∃assessesConcept.Concept
│   │   ├── CodingExercise ⊑ ∃hasTestCode.string
│   │   └── MultipleChoiceQuestion
│   └── Hint
├── Misconception ⊑ ∃remediatedBy.Concept
├── Library · DifficultyLevel · BloomLevel · Learner
```
Top-level classes are pairwise disjoint, and so are the five library classes.

### Object properties
| Property | Domain → Range | Characteristics |
|---|---|---|
| `hasPrerequisite` | Concept → Concept | sub-property of `dependsOn` · inverse `isPrerequisiteOf` |
| `dependsOn` | Concept → Concept | **transitive** (the reasoner infers indirect prerequisites) |
| `relatedTo` | Concept → Concept | symmetric (e.g. NumPy boolean masks ↔ pandas filtering) |
| `belongsToLibrary` | Concept → Library | functional |
| `libraryDependsOn` | Library → Library | transitive (pandas → NumPy → Python) |
| `hasDifficulty`, `targetsBloomLevel` | Concept/Exercise → level | functional |
| `assessesConcept` / `isAssessedBy` | Exercise ↔ Concept | inverses |
| `hasHint` | Exercise → Hint | |
| `addressesMisconception` | Exercise → Misconception | |
| `remediatedBy` | Misconception → Concept | |
| `hasMastered`, `isLearning`, `exhibitsMisconception` | Learner → … | used when exporting learner models |

### Data properties
`hasDescription, hasExplanation, hasExampleCode, estimatedMinutes, masteryThreshold, hasPrompt,
hasStarterCode, hasTestCode, hasSolutionCode, hasOptions (JSON list), correctOptionIndex, hasHintText,
hintOrder, errorPattern, levelValue, importStatement, documentationURL, libraryVersion`

### Working with it in Protégé (5.6+)
1. **File → Open** `ontology/python_its.owl`.
2. **Reasoner → HermiT → Start reasoner.** Look at the *Inferred* class hierarchy. Concepts are classified
   under `BeginnerConcept`, `FoundationalConcept`, `PandasDependentConcept` and so on, and `dependsOn` shows the
   full prerequisite chain of each concept.
3. **DL Query tab** (needs the reasoner running). Some useful queries:
   - `Concept and dependsOn value Py_Functions`: everything that eventually needs *Functions*
   - `inverse(dependsOn) value Sk_Pipeline`: everything you must know before *Pipelines*
   - `Exercise and assessesConcept some PandasConcept`
   - `ScikitLearnConcept and AdvancedConcept`
4. **Adding an exercise:** Individuals tab → create an individual of `CodingExercise`. Assert
   `assessesConcept`, `hasDifficulty` and `targetsBloomLevel`, and add `hasPrompt`, `hasStarterCode`, `hasTestCode`
   (plain `assert` statements; they can read the learner's variables and `__student_source__`) and
   `hasSolutionCode`. Add `Hint` individuals with `hasHintText` and `hintOrder`. Save as RDF/XML.
5. **Adding a concept:** create an individual of `Concept` (or a library class) with `belongsToLibrary`,
   `hasDifficulty`, `hasPrerequisite`, `hasExplanation` and `hasExampleCode`.
6. Run `python -m its.cli --validate` to catch cycles, concepts without exercises, or broken MCQs.

SPARQL examples are in `ontology/queries.sparql`. Run them with `python -m its.cli --sparql "..."`.

## 4. How the tutor decides (pedagogical model)

**Student model: Bayesian Knowledge Tracing** for each concept, with P(L0)=0.10, P(T)=0.20 and P(S)=0.10.
P(G) is 0.05 for coding exercises and 0.25 for 4-option MCQs. Every hint used shifts up to 60% of the evidence
from a correct answer toward "not known", so solving with hints earns less mastery credit. All parameters are
in `BKTParams`.

**Concept states**
- *Mastered:* P(known) ≥ `masteryThreshold` (0.95 by default, editable per concept in Protégé), or every
  exercise for the concept solved with P(known) ≥ 0.6.
- *Ready:* all `hasPrerequisite` concepts are mastered.
- *Locked:* otherwise.

**Sequencing.** The learner can set a goal: a library (for example scikit-learn) or a single concept. Only
the goal and its transitive prerequisites are scheduled. Among the *ready* concepts the tutor picks, in this
order:
1. concepts that `remediatedBy` points to for a misconception the learner showed recently
2. concepts already in progress
3. the next concept in a topological order of the prerequisite graph

**Exercise selection.** The tutor chooses the unsolved item whose difficulty best matches P(known): a quick
MCQ warm-up when P(known) is low, then harder coding tasks.

**Feedback**
- Graded hints come from the ontology, one level at a time.
- Error output is matched against the misconception library, and the learner sees an explanation of the
  misconception plus the concepts to review.
- After 3 failed attempts the worked solution is shown.
- A misconception is marked resolved once the learner passes an exercise that targets it.

**Export.** `Tutor.export_learner_to_owl(learner_id, "learners.owl")` writes the ontology plus a `Learner`
individual (`hasMastered`, `isLearning`, `exhibitsMisconception`). You can open it in Protégé, for example
to DL-query `Learner and hasMastered value Np_Broadcasting`.

## 5. Grader safety
Learner code runs in a separate `python -I` process with a 20 s time limit, and on Linux/macOS a 2 GB memory
limit. Matplotlib runs headless. This protects the tutor from crashes and infinite loops, but it is **not a
security sandbox**. For a public or multi-user deployment, run the grader in a container with no network
access (for example Docker with `--network none` and a read-only file system).

## 6. Ideas for extending it (and for a research write-up)
- **Evaluation:** a pre-test/post-test comparison with a control group, learning curves (error rate against
  practice opportunity for each concept, from the `attempts` table), and fitting BKT parameters from
  real data (for example with pyBKT).
- **Content:** more exercises per concept (BKT needs about 3–5 opportunities to work well), Jupyter-style
  multi-step tasks, and data-set based mini-projects that span libraries.
- **Smarter diagnosis:** AST-based checks (for example detecting `for` loops over NumPy arrays), or an LLM
  that turns test failures into Socratic hints grounded in the ontology's concept descriptions.
- **Semantic rules:** SWRL rules in Protégé, such as
  `Learner(?l) ∧ hasMastered(?l, ?c) ∧ isPrerequisiteOf(?c, ?d) → canStudy(?l, ?d)`.

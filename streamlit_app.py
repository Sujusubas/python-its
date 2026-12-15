"""Hosted study interface. Never execute visitor code on the server."""
from pathlib import Path
import streamlit as st
ROOT = Path(__file__).resolve().parent
if (ROOT / "its" / "knowledge_base.py").exists():
    from its.knowledge_base import KnowledgeBase
else:
    from knowledge_base import KnowledgeBase

DEFAULT_OWL = ROOT / "ontology" / "python_its.owl"
if not DEFAULT_OWL.exists():
    DEFAULT_OWL = ROOT / "python_its.owl"

st.set_page_config(page_title="PyDS Tutor", page_icon="📚")


@st.cache_data
def curriculum(version):
    kb = KnowledgeBase(str(DEFAULT_OWL))
    return ([kb.concepts[k] for k in kb.topological_order()],
            kb.exercises, kb.misconceptions)


lessons, exercises, mistakes = curriculum(Path(DEFAULT_OWL).stat().st_mtime_ns)
names = {c.id: c.label for c in lessons}
quizzes = [e for e in exercises.values() if e.kind == "mcq"]
passed = st.session_state.setdefault("passed", set())
st.sidebar.title("PyDS Tutor")
page = st.sidebar.radio("Study mode", ["Lessons", "Quiz", "Common mistakes"])
st.sidebar.caption(f"{len(lessons)} lessons · {len(exercises)} exercises")
score = st.sidebar.empty()
st.sidebar.caption("Quiz progress lasts for this browser session.")


def practice(e):
    st.subheader(e.label)
    st.write(e.prompt)
    if e.kind == "mcq":
        choice = st.radio("Choose one answer", range(len(e.options)),
                          format_func=lambda i: e.options[i], index=None, key=e.id)
        if st.button("Check answer", disabled=choice is None):
            if choice == e.answer:
                passed.add(e.id)
                st.success("Correct!")
            else:
                st.warning("Try again. Check the hints below.")
    else:
        st.caption("Practise locally. This site does not run submitted code.")
        if e.starter:
            st.code(e.starter, language="python")
    for i, hint in enumerate(e.hints, 1):
        with st.expander(f"Hint {i}"):
            st.write(hint)
    if e.kind == "coding" and e.solution:
        with st.expander("Compare your solution"):
            st.code(e.solution, language="python")


if page == "Lessons":
    topic = st.sidebar.selectbox("Topic", list(dict.fromkeys(c.library_label for c in lessons)))
    group = [c for c in lessons if c.library_label == topic]
    c = st.sidebar.selectbox("Lesson", group, format_func=lambda x: x.label)
    st.caption(f"{topic}  /  {c.difficulty}  /  {c.minutes} min")
    st.title(c.label)
    if c.prerequisites:
        st.info("Review first · " + ", ".join(names[p] for p in c.prerequisites))
    st.write(c.description)
    st.write(c.explanation)
    if c.example:
        st.code(c.example, language="python")
    if c.exercises:
        st.divider()
        key = st.selectbox("Practice", c.exercises, format_func=lambda k: exercises[k].label)
        practice(exercises[key])
elif page == "Quiz":
    st.title("Knowledge check")
    practice(st.selectbox("Question", quizzes, format_func=lambda e: e.label))
else:
    st.title("Common mistakes")
    m = st.selectbox("Misconception", list(mistakes.values()), format_func=lambda x: x.label)
    st.write(m.description)
    if m.remediation_concepts:
        st.info("Review · " + ", ".join(names[k] for k in m.remediation_concepts))
score.progress(len(passed) / max(1, len(quizzes)), text=f"Quiz · {len(passed)} of {len(quizzes)} correct")


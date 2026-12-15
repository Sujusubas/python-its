"""
Diagnosis and feedback: maps grader output onto Misconception individuals from the
ontology (each has an `errorPattern` regex and `remediatedBy` concepts).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

GENERIC = {
    "SyntaxError": "Python could not parse your code. Look at the line number in the message.",
    "IndentationError": "Check the indentation of the line mentioned in the message.",
    "NameError": "A name is used before it is defined. Check spelling and imports.",
    "TypeError": "An operation got a value of the wrong type. Print type(x) of the values involved.",
    "ValueError": "A function received a value of the right type but an inappropriate value.",
    "KeyError": "A key or column name does not exist.",
    "IndexError": "An index is outside the valid range.",
    "AttributeError": "That object does not have the attribute/method you used.",
    "AssertionError": "Your code runs, but produces a different result than expected.",
    "TimeoutError": "Your program did not finish in time. Look for a loop that never ends.",
    "ZeroDivisionError": "You divided by zero.",
}


@dataclass
class Diagnosis:
    misconceptions: list = field(default_factory=list)   # list[knowledge_base.Misconception]
    generic: str = ""

    @property
    def ids(self) -> list[str]:
        return [m.id for m in self.misconceptions]


def diagnose(result, exercise, kb) -> Diagnosis:
    if result.passed:
        return Diagnosis()
    text = result.error or ""
    expected = [kb.misconceptions[m] for m in exercise.misconceptions if m in kb.misconceptions]
    others = [m for m in kb.misconceptions.values() if m.id not in exercise.misconceptions]
    found = []
    for m in expected + others:            # misconceptions the exercise targets are checked first
        if m.pattern and re.search(m.pattern, text, flags=re.IGNORECASE):
            found.append(m)
    return Diagnosis(found[:2], GENERIC.get(result.error_type, ""))


def format_feedback(result, diagnosis: Diagnosis, kb) -> list[str]:
    """Human-readable feedback lines (used by CLI and web UI)."""
    if result.passed:
        return ["Correct!"]
    lines = [result.summary]
    for m in diagnosis.misconceptions:
        review = ", ".join(kb.concepts[c].label for c in m.remediation_concepts if c in kb.concepts)
        lines.append(f"Possible misconception: {m.label}. {m.description}"
                     + (f" (Review: {review})" if review else ""))
    if not diagnosis.misconceptions and diagnosis.generic:
        lines.append(diagnosis.generic)
    return lines

"""
Automatic assessment.

Coding exercises: the learner's code is executed in a separate Python process
(time-limited, memory-limited on Linux/macOS, headless Matplotlib), then the
exercise's test code (assert statements from the ontology) runs in the same
namespace (tests can inspect the raw code through `__student_source__`). The result says whether the learner's own code crashed or a test
failed, plus the error text that the feedback module matches against the
misconception library.

NOTE: this is process isolation, not a security sandbox. For a public
deployment run the grader inside a container (e.g. Docker with no network).
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from dataclasses import dataclass

TIMEOUT_S = 20
MEMORY_LIMIT_BYTES = 2 * 1024 ** 3

_RUNNER = r'''
import sys, traceback
student_src = open(sys.argv[1], encoding="utf-8").read()
test_src = open(sys.argv[2], encoding="utf-8").read()
ns = {"__name__": "__main__", "__student_source__": student_src}
try:
    exec(compile(student_src, "<your code>", "exec"), ns)
except BaseException:
    print("@@STAGE=student", file=sys.stderr)
    traceback.print_exc(limit=-3)
    sys.exit(1)
try:
    exec(compile(test_src, "<tests>", "exec"), ns)
except AssertionError as e:
    print("@@STAGE=test", file=sys.stderr)
    print("AssertionError: " + (str(e) or "a test assertion failed"), file=sys.stderr)
    sys.exit(2)
except BaseException:
    print("@@STAGE=test-error", file=sys.stderr)
    traceback.print_exc(limit=-2)
    sys.exit(3)
print("@@ALL_TESTS_PASSED")
'''


@dataclass
class GradeResult:
    passed: bool
    stage: str              # "passed" | "student" | "test" | "test-error" | "timeout" | "mcq"
    stdout: str = ""
    error: str = ""         # traceback / assertion text shown to the learner
    error_type: str = ""    # e.g. "KeyError", "AssertionError"

    @property
    def summary(self) -> str:
        if self.passed:
            return "All tests passed."
        return {
            "student": "Your code raised an error before the tests ran.",
            "test": "Your code ran, but a test failed.",
            "test-error": "Your code ran, but the tests could not find what they expected.",
            "timeout": f"Your code took longer than {TIMEOUT_S}s (infinite loop?).",
            "mcq": "That is not the correct option.",
        }.get(self.stage, "Not correct yet.")


def _limit_resources():  # pragma: no cover - runs in child process
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT_BYTES, MEMORY_LIMIT_BYTES))
        resource.setrlimit(resource.RLIMIT_CPU, (TIMEOUT_S, TIMEOUT_S + 1))
    except Exception:
        pass


def _error_type(err: str) -> str:
    for line in reversed(err.strip().splitlines()):
        head = line.split(":", 1)[0].strip()
        if head.endswith(("Error", "Exception", "Exit", "Interrupt")) or head == "AssertionError":
            return head.split(".")[-1]
    return ""


def run_code(student_code: str, test_code: str = "", timeout: int = TIMEOUT_S) -> GradeResult:
    with tempfile.TemporaryDirectory(prefix="its_") as tmp:
        files = {}
        for name, src in (("runner.py", _RUNNER), ("student.py", student_code), ("tests.py", test_code)):
            files[name] = os.path.join(tmp, name)
            with open(files[name], "w", encoding="utf-8") as f:
                f.write(src)
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
        env.update(MPLBACKEND="Agg", PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
        kwargs = dict(cwd=tmp, env=env, capture_output=True, text=True, timeout=timeout)
        if os.name == "posix":
            kwargs["preexec_fn"] = _limit_resources
        try:
            proc = subprocess.run([sys.executable, "-I", files["runner.py"],
                                   files["student.py"], files["tests.py"]], **kwargs)
        except subprocess.TimeoutExpired as e:
            out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
            return GradeResult(False, "timeout", out, "TimeoutError: execution time limit exceeded",
                               "TimeoutError")

    stdout = proc.stdout.replace("@@ALL_TESTS_PASSED", "").rstrip()
    if "@@ALL_TESTS_PASSED" in proc.stdout and proc.returncode == 0:
        return GradeResult(True, "passed", stdout)
    stage, err = "student", proc.stderr
    if "@@STAGE=" in err:
        marker, _, err = err.split("@@STAGE=", 1)[1].partition("\n")
        stage = marker.strip()
    err = err.replace(tmp, "").strip()
    return GradeResult(False, stage, stdout, err, _error_type(err))


def grade_mcq(selected: int, correct: int, options: list[str]) -> GradeResult:
    ok = selected == correct
    return GradeResult(ok, "passed" if ok else "mcq",
                       error="" if ok else f"You chose: {options[selected] if 0 <= selected < len(options) else selected}")


def grade(exercise, submission) -> GradeResult:
    """submission: code string for coding exercises, option index for MCQs."""
    if exercise.kind == "mcq":
        return grade_mcq(int(submission), int(exercise.answer), exercise.options)
    return run_code(str(submission), exercise.tests)

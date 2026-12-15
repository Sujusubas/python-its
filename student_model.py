"""
Student (learner) model.

Mastery of every ontology Concept is tracked with Bayesian Knowledge Tracing
(Corbett & Anderson, 1995). All data lives in a small SQLite database so the
tutor remembers learners between sessions.

    P(L0)  prior probability the concept is already known
    P(T)   probability of learning the concept at each practice opportunity
    P(S)   slip: probability of a wrong answer although the concept is known
    P(G)   guess: probability of a right answer although it is not known
"""
from __future__ import annotations

import json
import os
import sqlite3
import time
from dataclasses import dataclass

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DB = os.path.join(os.path.dirname(HERE), "data", "learners.db")


@dataclass(frozen=True)
class BKTParams:
    p_init: float = 0.10
    p_learn: float = 0.20
    p_slip: float = 0.10
    p_guess_coding: float = 0.05     # very hard to pass unit tests by chance
    p_guess_mcq: float = 0.25        # 4 options

    def guess(self, kind: str) -> float:
        return self.p_guess_mcq if kind == "mcq" else self.p_guess_coding


def bkt_update(p_known: float, correct: bool, kind: str = "coding",
               params: BKTParams = BKTParams(), hints_used: int = 0) -> float:
    """One BKT step. Using hints reduces the credit of a correct answer."""
    s, g = params.p_slip, params.guess(kind)

    def posterior(ok: bool) -> float:
        if ok:
            num = p_known * (1 - s)
            den = num + (1 - p_known) * g
        else:
            num = p_known * s
            den = num + (1 - p_known) * (1 - g)
        return num / den if den else p_known

    p = posterior(correct)
    if correct and hints_used:
        w = min(0.6, 0.2 * hints_used)           # each hint shifts evidence toward "not known"
        p = (1 - w) * p + w * posterior(False)
    p = p + (1 - p) * params.p_learn              # learning transition
    return max(0.001, min(0.999, p))


SCHEMA = """
CREATE TABLE IF NOT EXISTS learners (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    goal TEXT DEFAULT '',
    created REAL
);
CREATE TABLE IF NOT EXISTS knowledge (
    learner_id INTEGER, concept TEXT, p_known REAL,
    attempts INTEGER DEFAULT 0, correct INTEGER DEFAULT 0, updated REAL,
    PRIMARY KEY (learner_id, concept)
);
CREATE TABLE IF NOT EXISTS attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    learner_id INTEGER, exercise TEXT, concepts TEXT, correct INTEGER,
    hints_used INTEGER, stage TEXT, error_type TEXT, misconceptions TEXT,
    submission TEXT, ts REAL
);
CREATE TABLE IF NOT EXISTS learner_misconceptions (
    learner_id INTEGER, misconception TEXT, count INTEGER DEFAULT 0,
    last_seen REAL, resolved INTEGER DEFAULT 0,
    PRIMARY KEY (learner_id, misconception)
);
"""


class StudentModel:
    def __init__(self, db_path: str = DEFAULT_DB, params: BKTParams = BKTParams()):
        if db_path != ":memory:":
            os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
        self.db = sqlite3.connect(db_path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)
        self.params = params

    # ---------------- learners ----------------
    def get_or_create_learner(self, name: str) -> int:
        name = name.strip()
        row = self.db.execute("SELECT id FROM learners WHERE name=?", (name,)).fetchone()
        if row:
            return row["id"]
        cur = self.db.execute("INSERT INTO learners(name, created) VALUES (?, ?)", (name, time.time()))
        self.db.commit()
        return cur.lastrowid

    def learner_name(self, learner_id: int) -> str:
        row = self.db.execute("SELECT name FROM learners WHERE id=?", (learner_id,)).fetchone()
        return row["name"] if row else "?"

    def set_goal(self, learner_id: int, goal: str):
        self.db.execute("UPDATE learners SET goal=? WHERE id=?", (goal, learner_id))
        self.db.commit()

    def get_goal(self, learner_id: int) -> str:
        row = self.db.execute("SELECT goal FROM learners WHERE id=?", (learner_id,)).fetchone()
        return (row["goal"] or "") if row else ""

    # ---------------- knowledge ----------------
    def p_known(self, learner_id: int, concept: str) -> float:
        row = self.db.execute("SELECT p_known FROM knowledge WHERE learner_id=? AND concept=?",
                              (learner_id, concept)).fetchone()
        return row["p_known"] if row else self.params.p_init

    def knowledge(self, learner_id: int) -> dict[str, dict]:
        rows = self.db.execute("SELECT * FROM knowledge WHERE learner_id=?", (learner_id,)).fetchall()
        return {r["concept"]: dict(r) for r in rows}

    def set_p_known(self, learner_id: int, concept: str, p: float):
        self.db.execute(
            "INSERT INTO knowledge(learner_id, concept, p_known, updated) VALUES (?,?,?,?) "
            "ON CONFLICT(learner_id, concept) DO UPDATE SET p_known=excluded.p_known, updated=excluded.updated",
            (learner_id, concept, p, time.time()))
        self.db.commit()

    def record_attempt(self, learner_id: int, exercise, correct: bool, hints_used: int,
                       stage: str, error_type: str, misconceptions: list[str], submission) -> dict:
        """Update BKT for every concept the exercise assesses. Returns {concept: (before, after)}."""
        changes = {}
        now = time.time()
        for cid in exercise.concepts:
            before = self.p_known(learner_id, cid)
            after = bkt_update(before, correct, exercise.kind, self.params, hints_used)
            self.db.execute(
                "INSERT INTO knowledge(learner_id, concept, p_known, attempts, correct, updated) "
                "VALUES (?,?,?,1,?,?) ON CONFLICT(learner_id, concept) DO UPDATE SET "
                "p_known=excluded.p_known, attempts=attempts+1, correct=correct+excluded.correct, "
                "updated=excluded.updated",
                (learner_id, cid, after, int(correct), now))
            changes[cid] = (before, after)
        self.db.execute(
            "INSERT INTO attempts(learner_id, exercise, concepts, correct, hints_used, stage, error_type, "
            "misconceptions, submission, ts) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (learner_id, exercise.id, json.dumps(exercise.concepts), int(correct), hints_used, stage,
             error_type, json.dumps(misconceptions), str(submission), now))
        for m in misconceptions:
            self.db.execute(
                "INSERT INTO learner_misconceptions(learner_id, misconception, count, last_seen) "
                "VALUES (?,?,1,?) ON CONFLICT(learner_id, misconception) DO UPDATE SET "
                "count=count+1, last_seen=excluded.last_seen, resolved=0",
                (learner_id, m, now))
        self.db.commit()
        return changes

    def resolve_misconceptions_for(self, learner_id: int, misconception_ids: list[str]):
        for m in misconception_ids:
            self.db.execute("UPDATE learner_misconceptions SET resolved=1 WHERE learner_id=? AND misconception=?",
                            (learner_id, m))
        self.db.commit()

    def active_misconceptions(self, learner_id: int) -> list[dict]:
        rows = self.db.execute(
            "SELECT * FROM learner_misconceptions WHERE learner_id=? AND resolved=0 ORDER BY count DESC",
            (learner_id,)).fetchall()
        return [dict(r) for r in rows]

    def solved_exercises(self, learner_id: int) -> set[str]:
        rows = self.db.execute("SELECT DISTINCT exercise FROM attempts WHERE learner_id=? AND correct=1",
                               (learner_id,)).fetchall()
        return {r["exercise"] for r in rows}

    def exercise_attempt_counts(self, learner_id: int) -> dict[str, int]:
        rows = self.db.execute("SELECT exercise, COUNT(*) n FROM attempts WHERE learner_id=? GROUP BY exercise",
                               (learner_id,)).fetchall()
        return {r["exercise"]: r["n"] for r in rows}

    def history(self, learner_id: int, limit: int = 20) -> list[dict]:
        rows = self.db.execute("SELECT * FROM attempts WHERE learner_id=? ORDER BY id DESC LIMIT ?",
                               (learner_id, limit)).fetchall()
        return [dict(r) for r in rows]

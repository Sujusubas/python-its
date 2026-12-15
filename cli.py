"""
Terminal interface.

    python -m its.cli --name asha                 # start / resume tutoring
    python -m its.cli --name asha --goal ScikitLearn
    python -m its.cli --name asha --progress
    python -m its.cli --validate                  # check the ontology after editing it in Protégé
    python -m its.cli --sparql "SELECT ?c WHERE { ?c its:belongsToLibrary its:NumPy }"
"""
import argparse
import textwrap

from .tutor import Tutor, MASTERED, READY

BAR = "─" * 70


def show_progress(t, lid):
    for lib, info in t.progress(lid).items():
        n, tot = info["mastered"], info["total"]
        print(f"{info['label']:<14} {'█' * n}{'░' * (tot - n)} {n}/{tot}")


def read_code(starter):
    print("Type/paste your code. Finish with a line containing only END.")
    print("Commands instead of code:  :hint  :skip  :progress  :quit  :starter (show starter code)")
    if starter:
        print("Starter code:\n" + textwrap.indent(starter, "    "))
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            return ":quit"
        if not lines and line.strip().startswith(":"):
            return line.strip()
        if line.strip() == "END":
            return "\n".join(lines)
        lines.append(line)


def session(t: Tutor, name: str):
    lid = t.login(name)
    print(f"Welcome, {name}! Goal: {t.model.get_goal(lid) or 'whole curriculum'}")
    show_progress(t, lid)
    shown_lessons = set()
    while True:
        rec = t.recommend(lid)
        print(BAR)
        if rec.exercise is None:
            print(rec.reason)
            return
        if rec.concept not in shown_lessons:
            les = t.lesson(rec.concept)
            print(f"[{les['library']} · {les['difficulty']}] {les['title']}")
            print(f"Why now: {rec.reason}\n")
            print(les["explanation"])
            print("\nExample:\n" + textwrap.indent(les["example"], "    "))
            print(BAR)
            shown_lessons.add(rec.concept)
        ex = t.kb.exercises[rec.exercise]
        print(f"EXERCISE ({ex.kind}, {ex.difficulty}): {ex.prompt}\n")
        hints_used = 0
        while True:
            if ex.kind == "mcq":
                for i, o in enumerate(ex.options):
                    print(f"  {i + 1}. {o}")
                raw = input("Your answer (number, or :hint/:skip/:progress/:quit): ").strip()
                if raw.isdigit():
                    sub = int(raw) - 1
                else:
                    sub = raw
            else:
                sub = read_code(ex.starter)
            if sub == ":quit":
                print("Progress saved. Bye!")
                return
            if sub == ":progress":
                show_progress(t, lid)
                continue
            if sub == ":starter":
                print(ex.starter)
                continue
            if sub == ":skip":
                break
            if sub == ":hint":
                h = t.hint(ex.id, hints_used + 1)
                if h:
                    hints_used += 1
                    print(f"Hint {hints_used}: {h}")
                else:
                    print("No more hints for this exercise.")
                continue
            if isinstance(sub, str) and ex.kind == "mcq":
                print("Please type an option number.")
                continue
            res = t.submit(lid, ex.id, sub, hints_used)
            print()
            for m in res.messages:
                print("• " + m)
            if res.stdout:
                print("Your program printed:\n" + textwrap.indent(res.stdout, "    "))
            if res.error and not res.correct:
                print("Details:\n" + textwrap.indent(res.error[-1200:], "    "))
            for c, (b, a) in res.mastery_changes.items():
                print(f"  mastery[{t.kb.concepts[c].label}]: {b:.2f} → {a:.2f}")
            if res.solution:
                print("Worked solution:\n" + textwrap.indent(res.solution, "    "))
            if res.correct or res.solution:
                break


def main():
    ap = argparse.ArgumentParser(description="Ontology-based Python Data Science tutor")
    ap.add_argument("--name", help="learner name (progress is saved per name)")
    ap.add_argument("--goal", help="library id (CorePython, NumPy, Pandas, Matplotlib, ScikitLearn) or concept id; '' clears")
    ap.add_argument("--progress", action="store_true")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--path", action="store_true", help="print the learning path for the goal")
    ap.add_argument("--sparql")
    a = ap.parse_args()
    t = Tutor()
    if a.validate:
        probs = t.kb.validate()
        print("Ontology OK." if not probs else "\n".join(probs))
        print(f"{len(t.kb.concepts)} concepts, {len(t.kb.exercises)} exercises, "
              f"{len(t.kb.misconceptions)} misconceptions.")
        return
    if a.sparql:
        for row in t.kb.sparql(a.sparql):
            print(*[getattr(x, "name", x) for x in row], sep="\t")
        return
    if not a.name:
        a.name = input("Your name: ").strip() or "student"
    lid = t.login(a.name)
    if a.goal is not None:
        t.set_goal(lid, a.goal)
    if a.progress:
        show_progress(t, lid)
        return
    if a.path:
        states = t.concept_states(lid)
        for i, c in enumerate(t.goal_concepts(lid), 1):
            mark = {MASTERED: "✓", READY: "→"}.get(states[c], "·")
            print(f"{i:>2}. {mark} {t.kb.concepts[c].label} ({t.kb.concepts[c].library_label})")
        return
    session(t, a.name)


if __name__ == "__main__":
    main()

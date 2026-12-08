"""
Shared verifier and injector for Principia practice-question packs.

A pack is {concept_id: [question, ...]} where each question has
question, mathNotation, answer, choices, answerIndex, explanation.

verify() enforces, for every question:
  - exactly 4 unique choices, and choices[answerIndex] == answer
  - an explanation long enough to teach (>= 60 chars)
and, across the pack:
  - every CHECK (an answer re-derived from the arithmetic) matches
  - answerIndex is spread across all four positions (no "always B")

inject() appends each concept's questions to the end of its practice array.
It anchors on the '    ],' that closes the array at four-space indent:
bracket counting breaks on unbalanced '[' inside explanation strings.
"""
import re
from pathlib import Path


def verify(pack, checks, min_share=0.15):
    errors, total, spread = [], 0, {0: 0, 1: 0, 2: 0, 3: 0}
    for cid, qs in pack.items():
        for i, q in enumerate(qs):
            total += 1
            w = f"{cid}[{i}]"
            ch = q["choices"]
            if len(ch) != 4 or len(set(ch)) != 4:
                errors.append(f"{w}: need 4 unique choices")
            ai = q["answerIndex"]
            if not 0 <= ai < len(ch) or ch[ai] != q["answer"]:
                errors.append(f"{w}: choices[{ai}] != answer {q['answer']!r}")
            for f in ("question", "mathNotation", "explanation"):
                if not q.get(f, "").strip():
                    errors.append(f"{w}: empty {f}")
            if len(q["explanation"]) < 60:
                errors.append(f"{w}: explanation too short ({len(q['explanation'])})")
            spread[ai] += 1
    for cid, i, want in checks:
        got = pack[cid][i]["answer"]
        if got != want:
            errors.append(f"MATH CHECK {cid}[{i}]: stored {got!r}, re-derived {want!r}")
    low = [k for k, v in spread.items() if v < min_share * total]
    if low:
        errors.append(f"answerIndex positions {low} under-used: {spread}")
    print(f"{total} questions, answerIndex spread {spread}, {len(checks)} answers re-derived")
    for e in errors:
        print("  -", e)
    return not errors


def _ts(q, ind="      "):
    e = lambda v: v.replace("\\", "\\\\").replace("'", "\\'")
    ch = ", ".join(f"'{e(c)}'" for c in q["choices"])
    return (f"{ind}{{\n{ind}  question: '{e(q['question'])}',\n"
            f"{ind}  mathNotation: '{e(q['mathNotation'])}',\n"
            f"{ind}  answer: '{e(q['answer'])}',\n{ind}  choices: [{ch}],\n"
            f"{ind}  answerIndex: {q['answerIndex']},\n"
            f"{ind}  explanation: '{e(q['explanation'])}',\n{ind}}},")


def inject(path, pack):
    src = Path(path).read_text()
    n = 0
    for cid, qs in pack.items():
        ppos = src.index("practice: [", src.index(f"id: '{cid}'"))
        close = re.search(r"^    \],$", src[ppos:], re.MULTILINE)
        at = ppos + close.start()
        src = src[:at] + "\n".join(_ts(q) for q in qs) + "\n" + src[at:]
        n += len(qs)
    Path(path).write_text(src)
    print(f"injected {n} questions into {path}")

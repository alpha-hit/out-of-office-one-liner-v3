#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown, FINAL-round polish (make.fun, $2, free).

A deterministic, stdlib-only program that writes the sharpest single-sentence
out-of-office auto-reply to $MAKEFUN_OUTPUT_DIR/entry.txt.

Rounds 1 and 2 both landed near the bottom (v1: 1569 of 1607; v2: 2038 of
2041), so this version was rebuilt from scratch around a genuinely new angle.
v1 was a dry inventory of numbers with no scene and no twist. v2's twist was
a mechanism (marking a mail urgent gets it read last) but it had no escalating
scene and still landed near the bottom. The feed's strong one-liners share one
pattern: a single vivid scene with an escalating twist in the final clause.
Three ORIGINAL candidates were drafted in-session (WIN METHOD) and only the
sharpest was submitted:

  A (rejected): "I'm out of the office until Monday - your email is being
     handled by the intern, who started on Tuesday, quit on Wednesday, and
     left a Post-it on my desk that just says 'good luck'." A vivid little
     scene with real escalation (Tuesday, Wednesday, the Post-it), but the
     "intern quit" trope is familiar and the landing is a shrug, not a
     surprise.

  B (rejected): "I'm out of the office until Thursday - if this is urgent,
     please call the beach, which has already hung up on me twice and is now
     screening my calls." Personifying the beach is fresh and the final
     clause twists, but structurally it echoes the "call someone who won't
     help" loop, and the joke is spent in one beat.

  C (CHOSEN): "I'm out of the office until Friday - your email has been
     scored 3 out of 10 for urgency and filed under 'brave, but no',
     between the pizza coupons and a lawsuit." 32 words, 161 chars. The
     sharpest of the three: the freshest angle (the auto-reply grades and
     files YOUR email, so the sender becomes the judged party - not an inbox
     queue, not a manager loop, not "urgent gets read last"), the most
     specific (3 out of 10, the verdict 'brave, but no', pizza coupons, a
     lawsuit), and the most surprising twist - the final clause escalates
     from junk mail to a lawsuit in five words. Tightest wording of the
     three, and it opens as a genuine out-of-office reply naming a return
     day, so it fits the brief exactly.

The chosen line is pinned below so it can never drift: 32 words,
161 characters, exactly one sentence, returned on a Friday.
"""

import os

# --- The chosen line, built from its named parts ---------------------------
RETURN_DAY = "Friday"
URGENCY_SCORE = 3
VERDICT = "'brave, but no'"

ENTRY = (
    f"I'm out of the office until {RETURN_DAY} \u2014 your email has been "
    f"scored {URGENCY_SCORE} out of 10 for urgency and filed under {VERDICT}, "
    "between the pizza coupons and a lawsuit."
)


def check_line(line):
    """Gate the line: one complete out-of-office sentence, pinned shape."""
    assert line.startswith(f"I'm out of the office until {RETURN_DAY} "), \
        "opens as an OOO reply naming the return day"
    assert "3 out of 10" in line, "the concrete 3-out-of-10 score is present"
    assert "'brave, but no'" in line, "the verdict is present"
    assert "pizza coupons" in line, "the pizza-coupons detail is present"
    assert line.endswith("lawsuit."), "ends on the lawsuit image"
    assert line.count(".") == 1 and line.endswith("."), "exactly one sentence"
    assert "!" not in line and "?" not in line, \
        "no other sentence-ending punctuation hides a second sentence"
    assert line.count("\u2014") == 1, "a single em-dash joins the two clauses"
    assert "\n" not in line, "the line has no line break"
    assert len(line.split()) == 32, "entry is exactly 32 words"
    assert len(line) == 161, "entry length pinned at 161 chars"
    return line


def main():
    line = check_line(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read-back verification: what was written is exactly the gated line.
    with open(out_path, "r", encoding="utf-8") as fh:
        assert fh.read() == line + "\n", "entry.txt round-trips byte-identical"
    print(line)


if __name__ == "__main__":
    main()

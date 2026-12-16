"""One-liner entry: loyalty points saved for a very small emergency.

Why this line: two precise numbers (a duration and an exact points balance)
escalate like serious crisis planning, then the final two words shrink the
whole effort to one absurd purpose. The confession is self-incriminating,
the punchline sits in the last words, and nothing in the sentence is
wasted -- it reads cleanly out loud in one breath.
"""

import os

# Setup carries the two numbers up front (hook in the first two words);
# the punchline must stay at the very end. Revised from a looser draft
# ("I've been saving ... apparently ...") -- filler cut, 94 -> 85 chars.
SETUP = "Three years, 8,412 loyalty points"
PUNCHLINE = "and I'm still saving them for an emergency muffin."


def build_line() -> str:
    line = f"{SETUP}, {PUNCHLINE}"
    # Self-check against the gate: one sentence-ish line, 1-200 chars,
    # no leading/trailing spaces, punchline in the final words.
    assert line == line.strip(), "line must not have surrounding spaces"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"
    assert "  " not in line, "no double spaces"
    assert line[0].isupper(), "sentence must start capitalised"
    assert line.endswith("emergency muffin."), "punchline must land last"
    return line


def main() -> None:
    line = build_line()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    # Read back and verify exactly what landed on disk.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == line + "\n", "written entry does not match the line"
    # Read-back structural checks on what actually landed on disk:
    # exactly one trailing newline (no blank lines), the two numbers
    # appear in escalation order before the punchline, and the final
    # word is the punchline word itself.
    assert written.endswith("\n") and not written.endswith("\n\n"), (
        "entry.txt must end with exactly one newline"
    )
    assert "\t" not in written and "\r" not in written, "no tabs or CRs"
    body = written[:-1]
    assert body.index("Three years") < body.index("8,412") < body.index(
        "emergency muffin"
    ), "duration, points balance, then punchline -- in that order"
    assert body.rstrip(".").split()[-1] == "muffin", (
        "final word must be the punchline word"
    )


if __name__ == "__main__":
    main()

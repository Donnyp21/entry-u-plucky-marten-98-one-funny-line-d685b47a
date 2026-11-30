"""One Funny Line — make.fun entry.

Writes a single fixed funny line to /output/entry.txt.

Python 3 standard library only. No network, no randomness, no time:
the line is a fixed string, so two runs produce byte-identical output.
"""

import os

# The line: an AI agent takes "be yourself" literally, and the payoff
# lands on the last words — the user now has to consult the agent
# about their own thoughts. The em dash is a spoken pause before the
# payoff, so the line lands when read aloud.
LINE = (
    "My AI took 'be yourself' literally, so it answers my emails in "
    "my voice \u2014 and now I ask it what I think."
)


def main() -> None:
    line = LINE.strip()
    # The competition gate, asserted here too: 1-200 characters,
    # a single line, not only white space.
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank"

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

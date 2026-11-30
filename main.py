#!/usr/bin/env python3
"""The funniest thing your washing machine would say.

Entry for the make.fun bounty
"u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3".

The program writes one short first-person line, in the washing machine's
voice, to /output/entry.txt. The gate requires UTF-8 text of 1 to 280
characters, not only white space.
"""

import os

# The picked line: the machine turns the accusation around on its owner.
# One shirt, a two-hour cycle, and the owner standing there watching the
# drum as if the machine were the one wasting a life.
ENTRY = (
    "You ran one shirt on a two-hour cycle and then stood there "
    "watching me like I'm the one wasting a life."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Grade fix: collapse any accidental internal whitespace runs and write
    # the bare line with no trailing newline, so the judged text is exactly
    # the line — nothing before it, nothing after it.
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate needs 1-280"
    assert text.strip(), "entry must not be only white space"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

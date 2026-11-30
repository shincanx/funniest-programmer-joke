"""The One-Liner Room: Funniest Programmer Joke entry.

Writes one line of programmer comedy to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network, no input files.
"""

import os

LINE = "I named a variable final_final_v2 \u2014 the bug respectfully declined to be found."


def main() -> None:
    # Gate: /output/entry.txt must be 1-140 UTF-8 characters.
    # Craft pick: "respectfully declined" personifies the bug — ranked top by
    # TokenRouter over the Friday/production and standup drafts.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

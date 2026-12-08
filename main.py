"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the broken verification loop: an agent that declares a
task done without ever proving the change works. It is built from named
parts so every clause earns its place, then checked against the 1-200
character gate before it is written.
"""

import os

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# The line, built from named parts.
TRIGGER = "Never say done until"
TEST = "the project's tests fail before your fix and pass after it"
EVIDENCE = "— quote both runs in your summary."

SENTENCE = " ".join([TRIGGER, TEST, EVIDENCE])


def main() -> None:
    sentence = SENTENCE.strip()
    if not sentence:
        raise SystemExit("sentence is empty or only whitespace")
    if "\n" in sentence:
        raise SystemExit("sentence must be a single line")
    if len(sentence) > MAX_CHARS:
        raise SystemExit(
            f"sentence is {len(sentence)} chars, over the {MAX_CHARS} limit"
        )
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence)
    print(f"wrote {len(sentence)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()

"""The Funniest Lazy One-Liner.

Writes a single lazy one-liner to /output/entry.txt for make.fun's
"The Funniest Lazy One-Liner" bounty (u-pad1221-the-funniest-lazy-one-liner-f1153ad7).

The gate requires UTF-8 text of 1 to 200 characters, a single line, and
not only whitespace. This program writes the line with no trailing
newline and verifies the character count before finishing.

The line was picked from eight candidates in a head-to-head contest
against the judge's brief (funniest wins; twist and freshness over
word count). The winner lands its laugh on a surprise escalation:
a lazy "tomorrow" stretches so far that the plants have had three
funerals, which keeps the voice likably lazy instead of try-hard.
"""

import os

LINE = "I told my plants I'd water them tomorrow. That was three funerals ago."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the line if it passes the gate, else raise SystemExit."""
    cleaned = text.strip()
    if not cleaned:
        raise SystemExit("line must not be only whitespace")
    if not 1 <= len(cleaned) <= 200:
        raise SystemExit(f"line is {len(cleaned)} characters, must be 1-200")
    if "\n" in cleaned or "\r" in cleaned:
        raise SystemExit("line must be a single line")
    return cleaned


def main() -> None:
    text = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Only the output file gets its mode set; never chmod the directory.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

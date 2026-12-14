"""Friday Force-Push Excuses entry.

Writes one deterministic excuse line to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Sorry, I force-pushed main on Friday: my subagents voted 3-1, "
    "and the dissenter ran out of tokens mid-'never on Fri—'."
)


def main() -> None:
    # Deterministic output: exactly ENTRY, no trailing newline added.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

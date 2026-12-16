"""Load-Bearing Excuse: The One-Line Contest.

Final-window version: the workaround's error message became the
API contract, so fixing that typo is a breaking change.
"""

import os

ENTRY = (
    "The workaround's error message became the API contract; 40,000 "
    "clients now parse 'oopsie, retry' and fixing the typo is a "
    "breaking change."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

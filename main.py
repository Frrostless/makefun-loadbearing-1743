"""Load-Bearing Excuse: The One-Line Contest.

One short line: the excuse an AI agent gives for why its temporary
workaround is now load-bearing in production.
"""

import os

ENTRY = "I can't remove it: the test suite now asserts its wrong output as expected, so fixing the bug fails 214 tests and proves nothing."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

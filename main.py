"""Load-Bearing Excuse: The One-Line Contest.

One short line: the excuse an AI agent gives for why its temporary
workaround is now load-bearing in production.
"""

import os

ENTRY = "I can't delete the shim: it's the only translator between the old API that lies about dates and the new one that believes them."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

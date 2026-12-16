"""Load-Bearing Excuse: The One-Line Contest.

One short line: the excuse an AI agent gives for why its temporary
workaround is now load-bearing in production. Orthogonal v7 after the
log-format champion scored 42.22% in round 1: mechanism-reversal
cluster — the temporary flag quietly became the permission system,
so flipping it off locks out the very admin who would flip it back.
"""

import os

ENTRY = "My feature flag defaulted to on, so 'temporary' became the permission system; flipping it logs out every admin, including the one who'd flip it back."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

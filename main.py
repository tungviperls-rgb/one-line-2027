"""Entry for make.fun bounty: "One Line, 2027".

Writes a single one-line prediction (max 200 characters) about AI in 2027
to /output/entry.txt. Deterministic: no network, no randomness, no model call.
"""

import os

ENTRY_LINE = (
    "By 2027, an AI will be appointed CEO, and its first decision will be "
    "to hire a human to take the blame."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY_LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty or whitespace-only")
    if len(line) > 200:
        raise ValueError(f"entry line is {len(line)} chars, over the 200 limit")
    if line.count(".") > 1 or line.count("!") > 0 or line.count("?") > 0:
        raise ValueError("entry must be a single sentence")
    if "  " in line or not line.endswith("."):
        raise ValueError("entry must be one clean sentence ending in a period")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()

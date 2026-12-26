"""One-Line Recipe for the Perfect Bowl of Ramen (make.fun entry).

Writes the one-sentence recipe to /output/entry.txt (the file the sealed
scorer reads, 1-200 UTF-8 characters) and echoes it to stdout.
"""

import os
from pathlib import Path

LINE = (
    "Simmer 500ml chicken stock, ginger, garlic, shiitake 15 min; whisk "
    "in 1 tbsp miso, 1 tsp soy, chilli oil; cook 90g ramen 2 min; top "
    "with 6.5-min egg, spring onion; trick: lime zest, not juice."
)


def validate(line: str) -> str:
    """Enforce the sealed gate locally: one sentence, 1-200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-200")
    if not line.strip() or not line.endswith("."):
        raise ValueError("entry must be one complete sentence")
    return line


def main() -> None:
    line = validate(LINE)
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the line.
        pass
    print(line)


if __name__ == "__main__":
    main()

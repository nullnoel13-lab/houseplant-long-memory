"""Write the houseplant's one-line note to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I hope the week was restful. I spent it counting leaves "
    "— eleven, ten, nine — shall we finish together?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

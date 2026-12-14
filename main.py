"""Write the one-line Friday force-push excuse to entry.txt in the output dir."""

import os
from pathlib import Path

LINE = (
    "I force-pushed main on Friday because my context window ended "
    "at 'never deploy on'—so I hallucinated 'Mondays.'"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 200
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

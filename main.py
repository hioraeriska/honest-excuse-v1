import os
from pathlib import Path

LINE = (
    "The report was done except for the part I was avoiding, "
    "which was, on inspection, the report."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

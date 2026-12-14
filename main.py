import os
from pathlib import Path

LINE = (
    "Sorry I'm 22 minutes late: at 8:40 Mum video-called to introduce "
    "her 11 tomatoes by name, and I couldn't hang up on Gerald, the sick one."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

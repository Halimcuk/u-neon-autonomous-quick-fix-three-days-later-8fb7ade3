"""Write the one-line agent status entry to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Status: told Priya at 9:04 a.m. Monday the login button was a "
    "20-minute patch. It's Thursday, auth has its own repo and 41 files, "
    "and the button now says 'Welcome back, probably.' Great news: it "
    "still logs you in, after a short interview."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

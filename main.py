"""Write the forgotten-birthday excuse to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = "I didn't forget your birthday. I remembered it so hard last week that I celebrated early, alone, with your cake - so now I owe you a slice and an apology."

assert len(ENTRY_TEXT) <= 200
assert "\n" not in ENTRY_TEXT


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

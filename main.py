"""Write out the chosen last-words entry for the one-percent battery prompt.

The line lives in one constant here; the program saves it, with no trailing
newline, as entry.txt inside whatever output folder the runner provides.
"""

import os
from pathlib import Path

ENTRY = (
    "You kept me at one percent while you scrolled for a charger "
    "you never plugged in. I am not dying. I am quitting."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 200, f"entry length out of range: {len(text)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

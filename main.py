"""A house cat's one-line resignation letter (at most 25 words)."""
import os
from pathlib import Path

TEXT = (
    "Dear Human, I resign: the 6 a.m. yowling was unpaid overtime, "
    "the litter box a hostile workplace, and dinner was late twice."
)
LIMIT = 200
# Formal register played straight, like a note on the counter.
# Three grievances, escalating, the pettiest saved for last.
# 22 words, inside the 25-word brief and the 200-char gate.
# Feeding, litter and 6 a.m. yowling: the real frictions.
# The entry file gets exactly this line and a newline.


def write_entry() -> str:
    # Revised after a local run: check both caps the brief sets.
    assert TEXT.strip() == TEXT and "\n" not in TEXT
    assert 1 <= len(TEXT) <= LIMIT
    assert len(TEXT.split()) <= 25
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())

import os
from pathlib import Path

# One line, first person: the lift explains itself, petty detail first.
# The grudge is specific (one kid, one panel), the punchline lands last.
EXCUSE = (
    "I stopped between 3 and 4 because the kid from 3B lights every floor "
    "like a Christmas tree, and I wanted a quiet minute where nobody "
    "could press anything."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

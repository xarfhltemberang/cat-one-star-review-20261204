"""A house cat reviews the human's work-from-home setup. One star."""

import os
from pathlib import Path

# The verdict, assembled from the cat's three grievances:
# the laptop was occupied, the catering failed, and the chair was taken.
GRIEVANCES = [
    "1 star.",
    "Sat on the warm laptop 8 hours, human typed around me,",
    "no tuna, chair stolen.",
    "Terrible service, excellent nap spot.",
]

REVIEW = " ".join(GRIEVANCES)


def main() -> None:
    assert len(REVIEW) <= 130, f"review too long: {len(REVIEW)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

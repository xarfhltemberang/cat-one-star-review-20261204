import os
from pathlib import Path

LINE = "One star: my servant took my chair, the mouse is fake, my warm laptop talks back, then he calls ME unprofessional."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

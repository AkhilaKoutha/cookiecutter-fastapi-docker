import os
from pathlib import Path

project_dir = Path(os.getcwd())

# Make sure .venv/ is gitignored even if user adjusts template
with open(project_dir / ".gitignore", "a", encoding="utf-8") as f:
    f.write("\n.venv/\n__pycache__/\n.coverage\n.pytest_cache/\n.mypy_cache/\n.idea/\n.DS_Store\n.env\n")
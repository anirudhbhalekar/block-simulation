import sys
from pathlib import Path

project_root = Path.cwd().parent  # adjust if your notebook isn't directly inside notebooks/
if str(project_root) not in sys.path:
    sys.path.insert(1, str(project_root))
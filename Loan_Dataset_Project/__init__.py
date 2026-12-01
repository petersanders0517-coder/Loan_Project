"""Top level; package for Python_Project."""

import os
from pathlib import Path

BASEPATH = Path(__file__).parent
WORKDIR = Path(os.getenv("Linear Regression Training", BASEPATH.parent))
INPUT_DIR = WORKDIR / "Input"

os.chdir('..')

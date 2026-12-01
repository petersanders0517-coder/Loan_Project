import os
from pathlib import Path

BASEPATH = Path(__file__).parent
WORKDIR = Path(os.getenv("WORKDIR", BASEPATH.parent))
INPUT_DIR = WORKDIR / 'Input'
CONFIG_DIR = WORKDIR / 'Config'
MODEL_DIR = WORKDIR / 'Model'
OUTPUT_DIR = WORKDIR / 'Output'
UTILS_DIR = WORKDIR / 'Utils'
SCRIPTS_DIR = WORKDIR / 'Scripts'
EDA_DIR = WORKDIR / 'EDA'
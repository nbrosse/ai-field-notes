"""Copy into site/data/ the manuscript CSVs that the website charts read.

Run by Quarto before each render (pre-render, see _quarto.yml). The CSVs stay versioned in
manuscripts/data/: site/data/ is a copy, ignored by Git.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "manuscripts" / "data"
TARGET = HERE / "data"
FILES = ["history_employment.csv", "model_figure_scenarios.csv"]

TARGET.mkdir(exist_ok=True)
for name in FILES:
    shutil.copy2(SOURCE / name, TARGET / name)

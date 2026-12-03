#!/usr/bin/env python3
"""Keep the original command path working for installed clients."""
from pathlib import Path
from runpy import run_path

if __name__ == "__main__":
    run_path(str(Path(__file__).resolve().parent / "scripts" / Path(__file__).name), run_name="__main__")

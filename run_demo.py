"""Launch from the repository root: python3 run_demo.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from openjustice.server import main

if __name__ == "__main__":
    main()

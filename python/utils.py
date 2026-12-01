import sys
from pathlib import Path


def file_path(*, year: int, day: int) -> Path:
    return Path(f"../{'test-' if '-t' in sys.argv else ''}data/y{year}/d{day:02d}.txt")

import sys
from pathlib import Path


def day_input(*, year: int, day: int) -> str:
    return Path(
        f"../{'test-' if '-t' in sys.argv else ''}data/y{year}/d{day:02d}.txt"
    ).read_text()

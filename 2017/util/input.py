import os
from pathlib import Path


def get_input() -> str:
    return Path(os.environ["AOC_INPUT"]).read_text()


def get_input_lines() -> list[str]:
    text = Path(os.environ["AOC_INPUT"]).read_text()
    return [line.strip() for line in text.splitlines()]


def get_split_input(delimiter: str) -> list[str]:
    return Path(os.environ["AOC_INPUT"]).read_text().strip().split(delimiter)

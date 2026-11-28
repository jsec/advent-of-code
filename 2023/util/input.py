import os
from pathlib import Path


def get_input_array() -> list[str]:
    text = Path(os.environ["AOC_INPUT"]).read_text()
    return [line.strip() for line in text.splitlines()]


def get_input_matrix() -> list[list[str]]:
    return [list(line) for line in get_input_array()]


def get_split_input(delimiter: str) -> list[str]:
    return Path(os.environ["AOC_INPUT"]).read_text().split(delimiter)


def get_raw_input() -> str:
    return Path(os.environ["AOC_INPUT"]).read_text()

import re


def ints(text: str) -> list[int]:
    """Return every integer in the text, in order, including negative ones."""
    return [int(n) for n in re.findall(r"-?\d+", text)]

import hashlib

from util.input import get_input


def create_hash(salt: str, num: int) -> str:
    key = f"{salt}{num!s}"
    return hashlib.md5(key.encode(), usedforsecurity=False).hexdigest()


def run(salt: str, start: str) -> int:
    num = 0
    hashed = create_hash(salt, num)

    while not hashed.startswith(start):
        num += 1
        hashed = create_hash(salt, num)

    return num


salt = get_input().strip()
print("P1:", run(salt, "00000"))
print("P1:", run(salt, "000000"))

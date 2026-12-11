from enum import IntEnum
from typing import assert_never


class Opcode(IntEnum):
    ADD = 1
    MULT = 2
    HALT = 99


class VM:
    _mem: list[int]
    _ptr: int

    def __init__(self, program: list[int]):
        self._mem = program.copy()
        self._ptr = 0

    def run(self):
        op = Opcode(self._mem[self._ptr])

        while op != Opcode.HALT:
            match op:
                case Opcode.ADD:
                    self._add()
                case Opcode.MULT:
                    self._mult()
                case _:
                    assert_never(op)

            op = Opcode(self._mem[self._ptr])

    def read(self, slot: int) -> int:
        return self._mem[slot]

    def set(self, slot: int, value: int) -> None:
        self._mem[slot] = value

    def _add(self):
        left, right, target = self._mem[self._ptr + 1 : self._ptr + 4]
        self._mem[target] = self._mem[left] + self._mem[right]
        self._ptr += 4

    def _mult(self):
        left, right, target = self._mem[self._ptr + 1 : self._ptr + 4]
        self._mem[target] = self._mem[left] * self._mem[right]
        self._ptr += 4

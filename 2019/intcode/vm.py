from enum import IntEnum
from typing import assert_never


class Opcode(IntEnum):
    ADD = 1
    MULT = 2
    IN = 3
    OUT = 4
    JMP_TRUE = 5
    JMP_FALSE = 6
    LT = 7
    EQ = 8
    HALT = 99


class Mode(IntEnum):
    POSITION = 0
    IMMEDIATE = 1


class VM:
    _mem: list[int]
    _ptr: int
    _input: int
    _output: int

    def __init__(self, program: list[int], input_value: int = 0):
        self._mem = program.copy()
        self._ptr = 0
        self._input = input_value

    def run(self):  # noqa: C901
        while True:
            op = Opcode(self._mem[self._ptr] % 100)

            match op:
                case Opcode.ADD:
                    self._add()
                case Opcode.MULT:
                    self._mult()
                case Opcode.IN:
                    self._inp()
                case Opcode.OUT:
                    self._out()
                case Opcode.JMP_TRUE:
                    self._jmp_if_true()
                case Opcode.JMP_FALSE:
                    self._jmp_if_false()
                case Opcode.LT:
                    self._lt()
                case Opcode.EQ:
                    self._eq()
                case Opcode.HALT:
                    return
                case _:
                    assert_never(op)

    def read(self, ptr: int) -> int:
        return self._mem[ptr]

    def set(self, ptr: int, value: int) -> None:
        self._mem[ptr] = value

    def _add(self):
        left = self._read_param(1)
        right = self._read_param(2)
        target = self.read(self._ptr + 3)
        self.set(target, left + right)
        self._ptr += 4

    def _mult(self):
        left = self._read_param(1)
        right = self._read_param(2)
        target = self.read(self._ptr + 3)
        self.set(target, left * right)
        self._ptr += 4

    def _inp(self):
        target = self._mem[self._ptr + 1]
        self._mem[target] = self._input
        self._ptr += 2

    def _out(self):
        self._output = self._read_param(1)
        self._ptr += 2

    def _jmp_if_true(self):
        param = self._read_param(1)
        target = self._read_param(2)

        if param != 0:
            self._ptr = target
        else:
            self._ptr += 3

    def _jmp_if_false(self):
        param = self._read_param(1)
        target = self._read_param(2)

        if param == 0:
            self._ptr = target
        else:
            self._ptr += 3

    def _lt(self):
        left = self._read_param(1)
        right = self._read_param(2)
        target = self.read(self._ptr + 3)
        self.set(target, 1 if left < right else 0)
        self._ptr += 4

    def _eq(self):
        left = self._read_param(1)
        right = self._read_param(2)
        target = self.read(self._ptr + 3)
        self.set(target, 1 if left == right else 0)
        self._ptr += 4

    def _read_param(self, n: int):
        param = self.read(self._ptr + n)
        mode = self.read(self._ptr) // 10 ** (n + 1) % 10

        if mode == Mode.IMMEDIATE:
            return param

        return self.read(param)

    @property
    def output(self):
        return self._output

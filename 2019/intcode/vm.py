from collections import deque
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
    def __init__(self, program: list[int], inputs: list[int]) -> None:
        self._mem = program.copy()
        self._ptr = 0
        self._input = deque(inputs)
        self._output: int | None = None
        self._halted = False

    @property
    def output(self) -> int:
        if self._output is None:
            raise RuntimeError("The VM has not produced any output")
        return self._output

    @property
    def halted(self) -> bool:
        return self._halted

    def add_input(self, value: int) -> None:
        self._input.append(value)

    def read(self, ptr: int) -> int:
        return self._mem[ptr]

    def set(self, ptr: int, value: int) -> None:
        self._mem[ptr] = value

    def run(self) -> None:
        while not self._halted:
            op = Opcode(self.read(self._ptr) % 100)

            match op:
                case Opcode.ADD | Opcode.MULT | Opcode.LT | Opcode.EQ:
                    self._compute(op)
                case Opcode.IN:
                    if not self._input:
                        return
                    target = self.read(self._ptr + 1)
                    self.set(target, self._input.popleft())
                    self._ptr += 2
                case Opcode.OUT:
                    self._output = self._read_param(1)
                    self._ptr += 2
                case Opcode.JMP_TRUE:
                    self._jump_if(self._read_param(1) != 0)
                case Opcode.JMP_FALSE:
                    self._jump_if(self._read_param(1) == 0)
                case Opcode.HALT:
                    self._halted = True
                case _:
                    assert_never(op)

    def _jump_if(self, condition: bool) -> None:
        target = self._read_param(2)
        self._ptr = target if condition else self._ptr + 3

    def _compute(self, op: Opcode) -> None:
        left = self._read_param(1)
        right = self._read_param(2)

        match op:
            case Opcode.ADD:
                result = left + right
            case Opcode.MULT:
                result = left * right
            case Opcode.LT:
                result = int(left < right)
            case Opcode.EQ:
                result = int(left == right)
            case _:
                raise ValueError(f"Expected a compute opcode, got {op.name}")

        target = self.read(self._ptr + 3)
        self.set(target, result)
        self._ptr += 4

    def _read_param(self, n: int) -> int:
        param = self.read(self._ptr + n)
        mode = Mode(self.read(self._ptr) // 10 ** (n + 1) % 10)

        if mode == Mode.IMMEDIATE:
            return param

        return self.read(param)

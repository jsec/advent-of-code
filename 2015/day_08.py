import ast
import fileinput
import os


def p1():
    result = 0

    with fileinput.input(os.environ["AOC_INPUT"]) as lines:
        for line in lines:
            line = line.strip()
            result += len(line)
            result -= len(ast.literal_eval(line))

    return result


def p2():
    result = 0

    with fileinput.input(os.environ["AOC_INPUT"]) as lines:
        for line in lines:
            line = line.strip()
            result += line.count("\\") + line.count('"') + 2

    return result


print("P1:", p1())
print("P2:", p2())

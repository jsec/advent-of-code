"""Run or create Advent of Code solutions.

Usage:
    advent run YEAR DAY                Run YEAR/day_NN.*, downloading its input first if needed.
    advent run YEAR DAY --example [N]  Run it on example N (default 1) from the puzzle page.
    advent new YEAR DAY [--lang ts]    Create YEAR/day_NN.{py,ts} from templates/.
    advent fetch YEAR DAY              Download the input to inputs/YEAR/day_NN.txt.
"""

import os
import subprocess
import sys
from argparse import ArgumentParser
from pathlib import Path

from aocd import get_data
from aocd.examples import Example
from aocd.exceptions import AocdError
from aocd.models import Puzzle
from aocd_example_parser.extraction import _locators

REPO_ROOT = Path(__file__).resolve().parents[3]
INPUTS_DIR = REPO_ROOT / "inputs"
TEMPLATES_DIR = REPO_ROOT / "templates"

RUNNERS: dict[str, list[str]] = {
    ".py": [sys.executable],
    ".ts": ["node"],
    ".js": ["node"],
}


class AocError(Exception):
    pass


def day_name(day: int) -> str:
    return f"day_{day:02}"


def existing_solutions(year: int, day: int) -> list[Path]:
    return sorted((REPO_ROOT / str(year)).glob(f"{day_name(day)}.*"))


def find_solution(year: int, day: int) -> Path:
    solutions = existing_solutions(year, day)
    if not solutions:
        raise AocError(f"no solution file for {year}/{day_name(day)}")
    if len(solutions) > 1:
        names = ", ".join(path.name for path in solutions)
        raise AocError(
            f"{year}/{day_name(day)} has more than one solution file: {names}"
        )
    return solutions[0]


def ensure_input(year: int, day: int) -> Path:
    input_path = INPUTS_DIR / str(year) / f"{day_name(day)}.txt"
    if not input_path.exists():
        try:
            data = get_data(day=day, year=year)
        except AocdError as error:
            raise AocError(
                f"could not download {year}/{day_name(day)} input: {error}"
            ) from error
        input_path.parent.mkdir(parents=True, exist_ok=True)
        input_path.write_text(data)
    return input_path


def download_example(year: int, day: int, number: int) -> tuple[Path, Example | None]:
    """aocd-example-parser has a table of where the example is on each puzzle's page.
    For puzzles missing from that table, such as ones released after the installed
    version, it guesses, so the example can be wrong or missing. The part 2 answer
    only appears once part 1 is solved. A guessed example uses part 1's input, so its
    part 2 answer may not match it.

    If aocd finds no example with this number but the example file already exists,
    that file is used and there are no expected answers.
    """
    try:
        examples = Puzzle(year=year, day=day).examples
    except AocdError as error:
        raise AocError(
            f"could not download {year}/{day_name(day)} examples: {error}"
        ) from error
    path = INPUTS_DIR / str(year) / f"{day_name(day)}.example_{number}.txt"
    if 1 <= number <= len(examples):
        example = examples[number - 1]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(example.input_data)
        return path, example
    if path.exists():
        return path, None
    raise AocError(f"{year}/{day_name(day)} has {len(examples)} examples, not {number}")


def run_day(year: int, day: int, example_number: int | None) -> int:
    solution = find_solution(year, day)
    runner = RUNNERS.get(solution.suffix)
    if runner is None:
        raise AocError(f"no runner for {solution.suffix} files")

    example = None
    if example_number is None:
        input_path = ensure_input(year, day)
    else:
        input_path, example = download_example(year, day, example_number)

    try:
        completed = subprocess.run(  # noqa: S603
            [*runner, str(solution)],
            cwd=REPO_ROOT,
            env={**os.environ, "AOC_INPUT": str(input_path)},
            check=False,
        )
    except FileNotFoundError as error:
        raise AocError(f"could not run {runner[0]}: {error}") from error
    if example is not None:
        label = "" if f"{year}/{day:02}" in _locators() else " (guessed)"
        for part, answer in enumerate(example.answers, start=1):
            print(f"[EXPECTED {part}] -  {answer + label if answer else 'unknown'}")
    return completed.returncode


def new_day(year: int, day: int, lang: str) -> Path:
    existing = existing_solutions(year, day)
    if existing:
        raise AocError(f"{existing[0].relative_to(REPO_ROOT)} already exists")

    template = (TEMPLATES_DIR / f"day.{lang}").read_text()
    solution = REPO_ROOT / str(year) / f"{day_name(day)}.{lang}"
    solution.parent.mkdir(exist_ok=True)
    solution.write_text(template.replace("__DAY__", str(day)))
    return solution


def build_parser() -> ArgumentParser:
    puzzle_args = ArgumentParser(add_help=False)
    puzzle_args.add_argument("year", type=int)
    puzzle_args.add_argument("day", type=int)

    parser = ArgumentParser(description="Run or create Advent of Code solutions.")
    commands = parser.add_subparsers(dest="command", required=True)
    run_command = commands.add_parser(
        "run", parents=[puzzle_args], help="run a day's solution"
    )
    run_command.add_argument(
        "--example",
        type=int,
        nargs="?",
        const=1,
        metavar="N",
        help="run on example N (default 1) from the puzzle page",
    )
    new_command = commands.add_parser(
        "new", parents=[puzzle_args], help="create a day from a template"
    )
    new_command.add_argument("--lang", choices=["py", "ts"], default="py")
    commands.add_parser("fetch", parents=[puzzle_args], help="download a day's input")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    # Advent of Code has 12 puzzles a year from 2025 on, 25 before that.
    last_day = 12 if args.year >= 2025 else 25
    if not 1 <= args.day <= last_day:
        parser.error(f"{args.year} only has days 1 to {last_day}")
    try:
        if args.command == "run":
            return run_day(args.year, args.day, args.example)
        if args.command == "fetch":
            input_path = ensure_input(args.year, args.day)
            print(f"input at {input_path.relative_to(REPO_ROOT)}")
        else:
            solution = new_day(args.year, args.day, args.lang)
            print(f"created {solution.relative_to(REPO_ROOT)}")
    except AocError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Run a puzzle solution: aot <day> <part> [--input FILE | --example]."""

import argparse
import importlib
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUTS_DIR = PROJECT_ROOT / "inputs"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="aot", description="Run a puzzle solution.")
    parser.add_argument("day", type=int, help="day number (1-25)")
    parser.add_argument("part", type=int, choices=(1, 2), help="puzzle part (1 or 2)")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("-i", "--input", type=Path, help="input file (default: inputs/dayNN.txt)")
    source.add_argument("-e", "--example", action="store_true", help="use inputs/dayNN-example.txt")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if not 1 <= args.day <= 25:
        sys.exit(f"error: day must be between 1 and 25, got {args.day}")

    name = f"day{args.day:02d}"
    try:
        module = importlib.import_module(f"aot.days.{name}")
    except ModuleNotFoundError as e:
        if e.name != f"aot.days.{name}":
            raise
        sys.exit(f"error: no solution yet for day {args.day} (expected src/aot/days/{name}.py)")

    solve = getattr(module, f"part{args.part}", None)
    if solve is None:
        sys.exit(f"error: {name}.py has no part{args.part}() function")

    if args.input:
        path = args.input
    else:
        path = INPUTS_DIR / (f"{name}-example.txt" if args.example else f"{name}.txt")
    try:
        data = path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        sys.exit(f"error: input file not found: {path}")

    start = time.perf_counter()
    answer = solve(data)
    elapsed = time.perf_counter() - start
    print(answer)
    print(f"day {args.day} part {args.part} in {elapsed * 1000:.1f} ms", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

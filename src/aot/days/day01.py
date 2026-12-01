"""Day 1."""
import math

def parse(data: str) -> list[str]:
    return data.strip().splitlines()

def solve(numbers: list[str], mostcommon: bool) -> int:
    if not numbers:
        return 0

    counts: dict[int, int] = {} # this is dictionary to keep the results
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1

    result = sorted(counts, key=lambda x: counts[x], reverse=mostcommon)[:3]
    res = math.prod(int(x) for x in result)
    return res

def part1(data: str):
    lines = parse(data)
    print(solve(lines, True))

def part2(data: str):
    lines = parse(data)
    print(solve(lines, False))

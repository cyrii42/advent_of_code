import itertools
from pathlib import Path

from rich import print

import advent_of_code as aoc

CURRENT_FILE = Path(__file__)
YEAR = int(CURRENT_FILE.parts[-2])
DAY = int(CURRENT_FILE.stem.removeprefix("day")[0:2])

EXAMPLE_PART_ONE = "obbvb"
EXAMPLE_PART_TWO = "rybryb"
INPUT = aoc.get_input(YEAR, DAY)

PATTERN = "roygbv"


def part_one(data: str) -> int:
    pattern = itertools.cycle(PATTERN)
    total = 0

    for i, waypoint in enumerate(data):
        while True:
            if next(pattern) == waypoint:
                if i == len(data) - 1:
                    return total
                total += 1
                break
            total += 1
    return total


def count_distance(pattern: itertools.cycle, c1: str, c2: str) -> int:
    while True:
        if next(pattern) == c1:
            break
    total = 0
    while True:
        total += 1
        if next(pattern) == c2:
            return total


def find_furthest_waypoint(pattern: itertools.cycle, c1: str, remaining_colors: set[str]) -> tuple[str, int]:
    distance_dict: dict[str, int] = {c: count_distance(pattern, c1, c) for c in remaining_colors}
    distances_sorted = sorted(distance_dict.items(), key=lambda x: x[1], reverse=True)
    return distances_sorted[0]


def part_two(data: str) -> int:
    pattern = itertools.cycle(PATTERN)
    data_list = [c for c in data]

    total = 0
    next_waypoint = data_list[0]
    while data_list:
        next_waypoint, dist = find_furthest_waypoint(pattern, next_waypoint, set(data_list))
        total += dist
        data_list.pop(data_list.index(next_waypoint))
    return total


def main() -> None:
    print(f"Part One (example):  {part_one(EXAMPLE_PART_ONE)}")
    print(f"Part One (input):  {part_one(INPUT)}")
    print(f"Part Two (example):  {part_two(EXAMPLE_PART_TWO)}")
    print(f"Part Two (input):  {part_two(INPUT)}")


if __name__ == "__main__":
    main()

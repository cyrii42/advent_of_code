from collections import defaultdict
from pathlib import Path

from rich import print

import advent_of_code as aoc

CURRENT_FILE = Path(__file__)
YEAR = int(CURRENT_FILE.parts[-2])
DAY = int(CURRENT_FILE.stem.removeprefix("day")[0:2])

EXAMPLE = aoc.get_example(YEAR, DAY)
INPUT = aoc.get_input(YEAR, DAY)

def part_one(data: str, reverse: bool = True) -> int:
    id_list = [int(x) for x in data.splitlines()]
    id_dict = defaultdict(int)
    for container_id in id_list:
        id_dict[container_id] += 1
    most_common = sorted(id_dict.items(), key=lambda x: x[1], reverse=reverse)
    return most_common[0][0] * most_common[1][0] * most_common[2][0]


def part_two(data: str) -> int:
    return part_one(data, reverse=False)


def main() -> None:
    print(f"Part One (example):  {part_one(EXAMPLE)}")
    print(f"Part One (input):  {part_one(INPUT)}")
    print(f"Part Two (example):  {part_two(EXAMPLE)}")
    print(f"Part Two (input):  {part_two(INPUT)}")


if __name__ == "__main__":
    main()

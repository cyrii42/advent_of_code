import itertools
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Self

from rich import print

import advent_of_code as aoc

CURRENT_FILE = Path(__file__)
YEAR = int(CURRENT_FILE.parts[-2])
DAY = int(CURRENT_FILE.stem.removeprefix('day')[0:2])

EXAMPLE = aoc.get_example(YEAR, DAY)
INPUT = aoc.get_input(YEAR, DAY)

lights_regex = r"\[(?:\.|\#){0,}\]"
button_regex = r"\((?:\d|\,)+\)"
joltage_regex = r"\{(?:\d|\,)+\}"

@dataclass
class Machine:
    lights: list[int]
    end_state: list[int]
    buttons: list[tuple[int, ...]]
    counters: list[int]
    joltage: list[int]

    def reset_lights(self):
        self.lights = [0 for _ in range(len(self.lights))]

    def reset_counters(self):
        self.counters = [0 for _ in range(len(self.counters))]

    def press_button_part_one(self, button: tuple[int, ...]):
        for idx in button:
            self.lights[idx] = (self.lights[idx] + 1) % 2

    def press_button_part_two(self, button: tuple[int, ...]):
        for idx in button:
            self.counters[idx] += 1

    def solve_part_one(self):
        x = 1
        while True:
            for combo in itertools.combinations_with_replacement(self.buttons, x):
                for button in combo:
                    self.press_button_part_one(button)
                if self.lights == self.end_state:
                    return x
                else:
                    self.reset_lights()
            x += 1

    def solve_part_two(self):
        x = 1
        while True:
            for combo in itertools.combinations_with_replacement(self.buttons, x):
                for button in combo:
                    self.press_button_part_two(button)
                if self.counters == self.joltage:
                    return x
                else:
                    self.reset_counters()
            x += 1

    @classmethod
    def from_input(cls, input: str) -> Self:
        end_state = re.findall(lights_regex, input)[0]
        end_state = end_state.replace('.', '0').replace('#', '1')
        end_state = [int(x) for x in end_state if x.isdigit()]

        lights = [0 for _ in range(len(end_state))]

        buttons = []
        for x in re.findall(button_regex, input):
            button = x.removeprefix('(').removesuffix(')').split(',')
            button = tuple(int(x) for x in button)
            buttons.append(button)

        joltage = re.findall(joltage_regex, input)[0]
        joltage = joltage.removeprefix('{').removesuffix('}').split(',')
        joltage = [int(x) for x in joltage]

        counters = [0 for _ in range(len(joltage))]
            
        return cls(lights, end_state, buttons, counters, joltage)
        

def parse_data(data: str) -> list[Machine]:
    line_list = data.splitlines()
    return [Machine.from_input(x) for x in line_list]
    
def part_one(data: str):
    machine_list = parse_data(data)
    return sum(machine.solve_part_one() for machine in machine_list)

def part_two(data: str):
    machine_list = parse_data(data)
    return sum(machine.solve_part_two() for machine in machine_list)



def main():
    print(f"Part One (example):  {part_one(EXAMPLE)}")
    print(f"Part One (input):  {part_one(INPUT)}")
    print(f"Part Two (example):  {part_two(EXAMPLE)}")
    print(f"Part Two (input):  {part_two(INPUT)}")

    random_tests()

def random_tests():
    ...

       
if __name__ == '__main__':
    main()
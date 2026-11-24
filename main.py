
from rich import print

from advent_of_code.models import Puzzle


def main():
    puzzle = Puzzle.from_database(2015, 6)
    print(puzzle)
    
if __name__ == "__main__":
    main()

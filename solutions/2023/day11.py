from dataclasses import dataclass, field
from enum import IntEnum
from itertools import combinations
from pathlib import Path
from typing import NamedTuple

from rich import print

import advent_of_code as aoc

CURRENT_FILE = Path(__file__)
YEAR = int(CURRENT_FILE.parts[-2])
DAY = int(CURRENT_FILE.stem.removeprefix("day")[0:2])

EXAMPLE = aoc.get_example(YEAR, DAY)
INPUT = aoc.get_input(YEAR, DAY)


### FOUR DIRECTIONS
class Direction(IntEnum):
    UP = 0
    RIGHT = 1
    DOWN = 2
    LEFT = 3


# ROW, COL
DIRECTION_DELTAS = {
    Direction.UP: (-1, 0),
    Direction.RIGHT: (0, 1),
    Direction.DOWN: (1, 0),
    Direction.LEFT: (0, -1),
}


class NodeType(IntEnum):
    EMPTY = 0
    FILLED = 1


class Node(NamedTuple):
    row: int
    col: int
    node_type: NodeType


type NodeGraph = dict[Node, list[Node]]


def create_graph(node_dict: dict[tuple[int, int], Node]) -> NodeGraph:
    output_dict = {}

    for node in node_dict.values():
        neighbor_list = []
        for direction in Direction:
            dx, dy = DIRECTION_DELTAS[direction]
            try:
                neighbor = node_dict[(node.row + dx, node.col + dy)]
                neighbor_list.append(neighbor)
            except KeyError:
                continue
        output_dict[node] = neighbor_list

    return output_dict


class AlreadyExpanded(Exception): ...


@dataclass
class NodeDictColumn:
    nodes: list[Node] = field(repr=False)
    empty: bool
    col_num: int = field(init=False)

    def __post_init__(self) -> None:
        self.col_num = self.nodes[0].col


@dataclass
class NodeDictRow:
    nodes: list[Node] = field(repr=False)
    empty: bool
    row_num: int = field(init=False)

    def __post_init__(self) -> None:
        self.row_num = self.nodes[0].row


@dataclass
class NodeDict:
    data: dict[tuple[int, int], Node]
    factor: int = 2
    new_data: dict[tuple[int, int], Node] = field(default_factory=dict)

    @property
    def row_max(self) -> int:
        return max(row for row, _ in self.data)

    @property
    def rows(self) -> list[NodeDictRow]:
        return self.get_rows(self.data)

    @property
    def col_max(self) -> int:
        return max(col for _, col in self.data)

    @property
    def cols(self) -> list[NodeDictColumn]:
        return self.get_cols(self.data)

    def get_rows(self, data: dict[tuple[int, int], Node]) -> list[NodeDictRow]:
        row_max = max(row for row, _ in data)
        col_max = max(col for _, col in data)

        output_list: list[NodeDictRow] = []
        for row_num in range(row_max + 1):
            row_nodes: list[Node] = []
            for col_num in range(col_max + 1):
                row_nodes.append(data[(row_num, col_num)])
            empty = all(node.node_type == NodeType.EMPTY for node in row_nodes)
            row = NodeDictRow(nodes=row_nodes, empty=empty)
            output_list.append(row)
        return output_list

    def get_cols(self, data: dict[tuple[int, int], Node]) -> list[NodeDictColumn]:
        row_max = max(row for row, _ in data)
        col_max = max(col for _, col in data)

        output_list: list[NodeDictColumn] = []
        for col_num in range(col_max + 1):
            col_nodes: list[Node] = []
            for row_num in range(row_max + 1):
                col_nodes.append(data[(row_num, col_num)])
            empty = all(node.node_type == NodeType.EMPTY for node in col_nodes)
            col = NodeDictColumn(nodes=col_nodes, empty=empty)
            output_list.append(col)
        return output_list

    # def expand(self) -> None:
    #     if self.new_data:
    #         raise AlreadyExpanded

    #     start_data = {coords: node for coords, node in self.data.items()}
    #     start_rows = [row.nodes for row in self.get_rows(start_data)]
    #     start_cols = [col.nodes for col in self.get_cols(start_data)]

    #     new_rows: list[list[Node]] = []
    #     for row_num, row in enumerate(start_rows):
    #         new_row = ""
    #         for col in start_cols:
    #             new_row += "#" if col[row_num].node_type == NodeType.FILLED else "."
    #         new_rows.append(row)
    #         if sum(node.node_type for node in row) == 0:
    #             for _ in range(self.factor - 1):
    #                 new_rows.append(row)

    #     new_cols: list[list[int]] = []
    #     for col_num in range(len(start_cols)):
    #         col = [row[col_num].node_type.value for row in new_rows]
    #         new_cols.append(col)
    #         if sum(col) == 0:
    #             for _ in range(self.factor - 1):
    #                 new_cols.append(col)

    #     new_new_rows = []
    #     for row_num in range(len(new_rows)):
    #         row = ""
    #         row_ints = [col[row_num] for col in new_cols]
    #         for row_int in row_ints:
    #             row += "#" if row_int == 1 else "."
    #         new_new_rows.append(row)
    #     new_node_dict = NodeDict.from_list_data(new_new_rows, factor=self.factor)
    #     self.data = new_node_dict.data

    def print(self) -> None:
        for row in range(self.row_max + 1):
            row_chars = ""
            for col in range(self.col_max + 1):
                node = self.data[(row, col)]
                row_chars += "#" if node.node_type == NodeType.FILLED else "."
            print(row_chars)

    @classmethod
    def from_string_data(cls, data: str, factor: int = 2) -> NodeDict:
        line_list = data.splitlines()
        return NodeDict.from_list_data(line_list, factor=factor)

    @classmethod
    def from_list_data(cls, line_list: list[str], factor: int = 2) -> NodeDict:
        node_list: list[Node] = []
        for row, line in enumerate(line_list):
            for col, char in enumerate(line):
                node_type = NodeType.FILLED if char == "#" else NodeType.EMPTY
                node_list.append(Node(row, col, node_type))
        node_dict = NodeDict(data={(node.row, node.col): node for node in node_list}, factor=factor)
        return node_dict


def manhattan_distance(n1: Node, n2: Node) -> int:
    return abs(n1.row - n2.row) + abs(n1.col - n2.col)


def galaxy_distance(
    n1: Node, n2: Node, rows: list[NodeDictRow], cols: list[NodeDictColumn], factor: int
) -> int:
    min_row = min(n1.row, n2.row)
    max_row = max(n1.row, n2.row)
    min_col = min(n1.col, n2.col)
    max_col = max(n1.col, n2.col)

    num_rows = 0
    for row_num in range(min_row, max_row):
        row = next(row for row in rows if row.row_num == row_num)
        num_rows += factor if row.empty else 1

    num_cols = 0
    for col_num in range(min_col, max_col):
        col = next(col for col in cols if col.col_num == col_num)
        num_cols += factor if col.empty else 1

    return num_rows + num_cols


def part_one(data: str) -> int:
    nd = NodeDict.from_string_data(data)
    graph = create_graph(nd.data)
    rows, cols = nd.rows, nd.cols
    galaxies = [node for node in graph if node.node_type == NodeType.FILLED]
    combos = combinations(galaxies, 2)

    output = 0
    for n1, n2 in combos:
        output += galaxy_distance(n1, n2, rows, cols, factor=2)
    return output


def part_two(data: str) -> int:
    nd = NodeDict.from_string_data(data)
    graph = create_graph(nd.data)
    rows, cols = nd.rows, nd.cols
    galaxies = [node for node in graph if node.node_type == NodeType.FILLED]
    combos = combinations(galaxies, 2)

    output = 0
    for n1, n2 in combos:
        output += galaxy_distance(n1, n2, rows, cols, factor=1_000_000)
    return output


def main() -> None:
    print(f"Part One (example):  {part_one(EXAMPLE)}")
    print(f"Part One (input):  {part_one(INPUT)}")
    print(f"Part Two (example):  {part_two(EXAMPLE)}")
    print(f"Part Two (input):  {part_two(INPUT)}")


if __name__ == "__main__":
    main()

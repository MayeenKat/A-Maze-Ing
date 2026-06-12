"""
Maze generation using DFS Recursive Backtracking.
"""

from random import Random

from cell import Cell
from cell import EAST
from cell import NORTH
from cell import SOUTH
from cell import WEST


class MazeGenerator:
    """
    Generates a maze using DFS recursive backtracking.

    Attributes:
        width: maze width
        height: maze height
        grid: 2D list of cells
    """

    def __init__(
        self,
        width: int,
        height: int,
        seed: int | None = None
    ) -> None:
        """
        Initialize maze generator.

        Args:
            width: maze width
            height: maze height
            seed: random seed
        """

        self.width = width
        self.height = height

        self.random = Random(seed)

        self.grid: list[list[Cell]] = [
            [Cell() for _ in range(width)]
            for _ in range(height)
        ]

    def generate(self) -> None:
        """
        Generate maze using DFS.
        """

        start_x = 0
        start_y = 0

        self.grid[start_y][start_x].visited = True

        stack: list[tuple[int, int]] = [
            (start_x, start_y)
        ]

        while stack:

            current_x, current_y = stack[-1]

            neighbors = self._get_unvisited_neighbors(
                current_x,
                current_y
            )

            if neighbors:

                (
                    next_x,
                    next_y,
                    current_wall,
                    next_wall
                ) = self.random.choice(neighbors)

                self._remove_wall(
                    current_x,
                    current_y,
                    next_x,
                    next_y,
                    current_wall,
                    next_wall
                )

                self.grid[next_y][next_x].visited = True

                stack.append(
                    (next_x, next_y)
                )

            else:
                stack.pop()

    def _get_unvisited_neighbors(
        self,
        x: int,
        y: int
    ) -> list[tuple[int, int, int, int]]:
        """
        Return all unvisited neighbours.

        Returns:
            list of:
            (
                nx,
                ny,
                current_wall,
                neighbour_wall
            )
        """

        neighbors = []

        directions = [
            (
                x,
                y - 1,
                NORTH,
                SOUTH
            ),
            (
                x + 1,
                y,
                EAST,
                WEST
            ),
            (
                x,
                y + 1,
                SOUTH,
                NORTH
            ),
            (
                x - 1,
                y,
                WEST,
                EAST
            ),
        ]

        for (
            nx,
            ny,
            current_wall,
            neighbor_wall
        ) in directions:

            if (
                0 <= nx < self.width
                and
                0 <= ny < self.height
            ):

                if not self.grid[ny][nx].visited:

                    neighbors.append(
                        (
                            nx,
                            ny,
                            current_wall,
                            neighbor_wall
                        )
                    )

        return neighbors

    def _remove_wall(
        self,
        x: int,
        y: int,
        nx: int,
        ny: int,
        current_wall: int,
        neighbor_wall: int
    ) -> None:
        """
        Remove wall between two cells.
        """

        self.grid[y][x].walls &= ~current_wall

        self.grid[ny][nx].walls &= ~neighbor_wall

    def get_grid(self) -> list[list[Cell]]:
        """
        Return generated maze.
        """

        return self.grid

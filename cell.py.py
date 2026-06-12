"""Cell representation for the maze."""

from dataclasses import dataclass

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


@dataclass
class Cell:
    """Represents a single maze cell."""

    walls: int = 15
    visited: bool = False

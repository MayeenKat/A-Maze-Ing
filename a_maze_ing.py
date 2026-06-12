import sys

from config_parser import load_config
from maze import MazeGenerator


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        return

    cfg = load_config(sys.argv[1])

    maze = MazeGenerator(
        cfg["WIDTH"],
        cfg["HEIGHT"],
        cfg["SEED"]
    )

    maze.generate()

    maze.save(
        cfg["OUTPUT_FILE"],
        cfg["ENTRY"],
        cfg["EXIT"]
    )


if __name__ == "__main__":
    main()

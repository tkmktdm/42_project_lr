"""Display a maze output file in the terminal with ANSI colours."""

import os
from collections.abc import Callable
from dataclasses import dataclass

from common import Direction

RESET = "\033[0m"
CLEAR = "\033[2J\033[H"
BLOCK = "  "

FLOOR = "\033[44m"
ROUTE = "\033[42m"
ENTRY = "\033[45m"
EXIT = "\033[41m"
PATTERN_42 = "\033[100m"
WALL_COLORS = ["\033[47m", "\033[43m", "\033[46m"]

ALL_WALLS = 15
MAX_FILE_SIZE = 1_000_000
HEX_DIGITS = "0123456789abcdefABCDEF"

MOVES: dict[str, tuple[Direction, int, int]] = {
    "N": (Direction.NORTH, 0, -1),
    "E": (Direction.EAST, 1, 0),
    "S": (Direction.SOUTH, 0, 1),
    "W": (Direction.WEST, -1, 0),
}

MENU = (
    "=== A-Maze-ing ===\n"
    "1. Re-generate a new maze\n"
    "2. Show / Hide the shortest path\n"
    "3. Rotate the wall colours\n"
    "4. Quit"
)


class MazeFileError(Exception):
    """Raised when the output file cannot be displayed."""


@dataclass
class MazeData:
    """Content of a maze output file.

    Attributes:
        grid: Walls of each cell, indexed as grid[y][x].
        entry: Entry cell (x, y).
        exit: Exit cell (x, y).
        path: Shortest path from entry to exit, made of N, E, S, W.
    """

    grid: list[list[int]]
    entry: tuple[int, int]
    exit: tuple[int, int]
    path: str


def parse_coord(text: str, width: int, height: int) -> tuple[int, int]:
    """Parse "x,y" and check that it is inside the maze.

    Args:
        text: Coordinate text such as "0,0".
        width: Maze width in cells.
        height: Maze height in cells.

    Returns:
        The coordinate as (x, y).

    Raises:
        MazeFileError: If the text is not a valid coordinate.
    """
    parts = text.split(",")
    if len(parts) != 2 or not all(
        p.isascii() and p.isdigit() for p in parts
    ):
        raise MazeFileError(f"invalid coordinate: {text!r}")
    x, y = int(parts[0]), int(parts[1])
    if not (0 <= x < width and 0 <= y < height):
        raise MazeFileError(f"coordinate out of the maze: {text!r}")
    return x, y


def read_output(path: str) -> MazeData:
    """Read a maze output file.

    Args:
        path: Path of the output file.

    Returns:
        The parsed maze.

    Raises:
        MazeFileError: If the file is missing or malformed.
    """
    if not os.path.isfile(path):
        raise MazeFileError(f"not a regular file: {path}")
    with open(path, encoding="utf-8") as f:
        text = f.read(MAX_FILE_SIZE + 1)
    if len(text) > MAX_FILE_SIZE:
        raise MazeFileError(f"file is too large: {path}")

    lines = text.splitlines()
    try:
        blank = lines.index("")
    except ValueError:
        raise MazeFileError("no empty line after the maze") from None
    rows = lines[:blank]
    footer = lines[blank + 1:]
    if not rows or len(footer) < 3:
        raise MazeFileError("maze rows or entry/exit/path are missing")

    width = len(rows[0])
    grid: list[list[int]] = []
    for row in rows:
        if len(row) != width:
            raise MazeFileError("maze rows have different lengths")
        if any(c not in HEX_DIGITS for c in row):
            raise MazeFileError(f"not a hexadecimal row: {row!r}")
        grid.append([int(c, 16) for c in row])

    height = len(grid)
    entry = parse_coord(footer[0], width, height)
    exit_ = parse_coord(footer[1], width, height)
    route = footer[2]
    if any(c not in MOVES for c in route):
        raise MazeFileError(f"invalid path: {route!r}")
    return MazeData(grid, entry, exit_, route)


def route_points(data: MazeData) -> list[tuple[int, int]]:
    """Return the canvas points (row, col) covered by the path.

    Args:
        data: The parsed maze.

    Returns:
        Canvas points of the cells and of the open walls between them.

    Raises:
        MazeFileError: If the path goes through a wall.
    """
    x, y = data.entry
    points = [(2 * y + 1, 2 * x + 1)]
    for letter in data.path:
        direction, dx, dy = MOVES[letter]
        if data.grid[y][x] & direction.value:
            raise MazeFileError("the path goes through a wall")
        points.append((2 * y + 1 + dy, 2 * x + 1 + dx))
        x, y = x + dx, y + dy
        if not (0 <= y < len(data.grid) and 0 <= x < len(data.grid[0])):
            raise MazeFileError("the path goes out of the maze")
        points.append((2 * y + 1, 2 * x + 1))
    if (x, y) != data.exit:
        raise MazeFileError("the path does not reach the exit")
    return points


def build_canvas(
    data: MazeData, show_path: bool, wall_color: str
) -> list[list[str]]:
    """Build the colour of every block of the picture.

    Args:
        data: The parsed maze.
        show_path: Whether the shortest path is drawn.
        wall_color: ANSI colour of the walls.

    Returns:
        A (2 * height + 1) x (2 * width + 1) grid of ANSI colours.
    """
    height = len(data.grid)
    width = len(data.grid[0])
    canvas = [[wall_color] * (2 * width + 1) for _ in range(2 * height + 1)]

    for y, row in enumerate(data.grid):
        for x, cell in enumerate(row):
            cy, cx = 2 * y + 1, 2 * x + 1
            if cell == ALL_WALLS:
                canvas[cy][cx] = PATTERN_42
                if x + 1 < width and row[x + 1] == ALL_WALLS:
                    canvas[cy][cx + 1] = PATTERN_42
                if y + 1 < height and data.grid[y + 1][x] == ALL_WALLS:
                    canvas[cy + 1][cx] = PATTERN_42
                continue
            canvas[cy][cx] = FLOOR
            if not cell & Direction.EAST.value:
                canvas[cy][cx + 1] = FLOOR
            if not cell & Direction.SOUTH.value:
                canvas[cy + 1][cx] = FLOOR

    if show_path:
        for r, c in route_points(data):
            canvas[r][c] = ROUTE
    ex, ey = data.entry
    canvas[2 * ey + 1][2 * ex + 1] = ENTRY
    xx, xy = data.exit
    canvas[2 * xy + 1][2 * xx + 1] = EXIT
    return canvas


def render(canvas: list[list[str]]) -> str:
    """Turn the canvas into a printable string.

    Args:
        canvas: Grid of ANSI colours from build_canvas.

    Returns:
        The picture, one line per canvas row.
    """
    lines = ["".join(color + BLOCK for color in row) + RESET
             for row in canvas]
    return "\n".join(lines)


def run_menu(path: str, regenerate: Callable[[], None] | None) -> None:
    """Draw the maze and handle the menu until the user quits.

    Args:
        path: Path of the output file to display.
        regenerate: Called on "Re-generate" before reading the file
            again. If None, the same file is read again.

    Raises:
        MazeFileError: If the file cannot be displayed.
    """
    data = read_output(path)
    show_path = True
    color_index = 0
    message = ""
    while True:
        canvas = build_canvas(data, show_path, WALL_COLORS[color_index])
        print(CLEAR + render(canvas))
        print(MENU)
        if message:
            print(message)
        try:
            choice = input("Choice? (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        message = ""
        if choice == "1":
            if regenerate is not None:
                regenerate()
            data = read_output(path)
        elif choice == "2":
            show_path = not show_path
        elif choice == "3":
            color_index = (color_index + 1) % len(WALL_COLORS)
        elif choice == "4":
            return
        else:
            message = f"Invalid choice: {choice!r}"


def display(
    path: str = "output_example.txt",
    regenerate: Callable[[], None] | None = None,
) -> None:
    """Show the maze and the menu. Never raise on a bad file.

    Args:
        path: Path of the output file to display.
        regenerate: Function that creates a new maze file.
    """
    try:
        run_menu(path, regenerate)
    except (MazeFileError, OSError, UnicodeDecodeError) as e:
        print(f"Error: {e}")
    finally:
        print(RESET, end="")

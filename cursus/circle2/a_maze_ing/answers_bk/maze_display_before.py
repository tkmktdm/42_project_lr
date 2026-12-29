#!/usr/bin/env python3

from common import Direction, Color


def display() -> None:
    block = "  "
    wall = Color.WHITE.value + block
    path = Color.BLUE.value + block
    reset = Color.RESET.value

    with open("output_example.txt") as f:
        try:
            width = len(f.readline().rstrip("\n"))
            f.seek(0)

            print(wall * (2 * width + 1) + reset)

            for line in f:
                line = line.rstrip("\n")

                print(wall, end="")
                for cell in line:
                    print(path, end="")
                    if int(cell, 16) & Direction.EAST.value:
                        print(wall, end="")
                    else:
                        print(path, end="")
                print(reset)

                print(wall, end="")
                for cell in line:
                    if int(cell, 16) & Direction.SOUTH.value:
                        print(wall, end="")
                    else:
                        print(path, end="")
                    print(wall, end="")
                print(reset)
        finally:
            print(reset)

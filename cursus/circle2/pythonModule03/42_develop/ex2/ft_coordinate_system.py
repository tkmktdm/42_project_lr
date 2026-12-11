#!/usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        line = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x_str, y_str, z_str = line.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        text = ""
        try:
            text = x_str.strip()
            x = float(text)
            text = y_str.strip()
            y = float(text)
            text = z_str.strip()
            z = float(text)
        except ValueError as e:
            print(f"Error on parameter '{text}': {e}")
            continue
        return (x, y, z)


def distance(
    a: tuple[float, float, float], b: tuple[float, float, float]
) -> float:
    x1, y1, z1 = a
    x2, y2, z2 = b
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    first = get_player_pos()
    x, y, z = first
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={x}, Y={y}, Z={z}")
    print(f"Distance to center: {round(distance((0.0, 0.0, 0.0), first), 4)}")
    print("Get a second set of coordinates")
    second = get_player_pos()
    print(
        "Distance between the 2 sets of coordinates: "
        f"{round(distance(first, second), 4)}"
    )


if __name__ == "__main__":
    try:
        coordinate_system()
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted - exiting")
    # Exit cleanly on Ctrl-D / Ctrl-C instead of crashing

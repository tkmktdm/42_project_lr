#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, days_old: int) -> None:
        self.name = name
        self.height = height
        self.days_old = days_old

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days_old} days old")

    def grow(self, amount: float) -> None:
        self.height += amount

    def age(self, days: int = 1) -> None:
        self.days_old += days


def ft_plant_growth() -> None:
    rose = Plant("Rose", 25.0, 30)
    grow_size = 0.8
    start_height = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        rose.grow(grow_size)
        rose.age()
        print(f"=== Day {i} ===")
        rose.show()
    print(f"Growth this week: {round(rose.height - start_height, 1)}cm")


if __name__ == "__main__":
    ft_plant_growth()

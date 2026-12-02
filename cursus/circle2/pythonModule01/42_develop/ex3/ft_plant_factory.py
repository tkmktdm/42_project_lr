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


def ft_plant_factory() -> None:
    rose = Plant("Rose", 25, 30)
    oak = Plant("Oak", 200, 365)
    cactus = Plant("Cactus", 5, 90)
    sunflower = Plant("Sunflower", 80, 45)
    fern = Plant("Fern", 15, 120)
    plants = [rose, oak, cactus, sunflower, fern]
    print("=== Plant Factory Output ===")
    for i in plants:
        print("Created: ", end="")
        i.show()


if __name__ == "__main__":
    ft_plant_factory()

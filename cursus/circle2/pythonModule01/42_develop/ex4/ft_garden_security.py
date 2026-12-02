#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, days_old: int) -> None:
        self._name = name
        self._height = 0.0
        self._days_old = 0
        self.set_height(height)
        self.set_age(days_old)

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._days_old} days old")

    def grow(self, amount: float) -> None:
        self.set_height(self._height + amount)

    def age(self, days: int = 1) -> None:
        self.set_age(self._days_old + days)

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def set_age(self, days_old: int) -> bool:
        if days_old < 0:
            print(f"{self._name}: Error, age can't be negative")
            return False
        self._days_old = days_old
        return True

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days_old


def update_height(plant: Plant, height: float) -> None:
    if plant.set_height(height):
        print(f"Height updated: {plant.get_height()}cm")
    else:
        print("Height update rejected")


def update_age(plant: Plant, days_old: int) -> None:
    if plant.set_age(days_old):
        print(f"Age updated: {plant.get_age()} days")
    else:
        print("Age update rejected")


def ft_garden_security() -> None:
    rose = Plant("Rose", 15.0, 10)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    rose.show()
    print()

    update_height(rose, 25)
    update_age(rose, 30)
    print()

    update_height(rose, -25)
    update_age(rose, -30)
    print()

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_garden_security()

"""
Exercise 2 : Plant Growth Simulator
- create a program that store data of different plants
and update their data

This program will demonstrate how to:
- use an existing Class in Python
- create some function in a class
- update the data of each object
- show the data with a iteration function
"""


from typing import List


class Plant:
    def __init__(self, name: str, height: int, age_in_days: int) -> None:
        self.name = name
        self.height = height
        self.initial_height = height
        self.age_in_days = age_in_days

    """ function to increase the height of the plant"""
    def grow(self, amount: int = 1) -> None:
        self.height += amount

    """ function to increase the age of the plant"""
    def age(self, days: int = 1) -> None:
        self.age_in_days += days

    """ function to show the info of a plant """
    def get_info(self) -> str:
        return (f"{self.name}: {self.height}cm, {self.age_in_days} days old")

    """ function to show the growth of the height """
    def get_growth(self) -> None:
        return self.height - self.initial_height


def main() -> None:

    plants: List[Plant] = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120)
    ]
    # Simulate 6 days of growth (days 2 - 7)
    print("=== Day 1 ===")
    for plant in plants:
        print(f"{plant.get_info()}")
    for day in range(2, 8):
        for plant in plants:
            plant.grow()
            plant.age()

    print("=== Day 7 ===")
    for plant in plants:
        print(f"{plant.get_info()}")
        print(f"Growth this week: +{plant.get_growth()}cm")


if __name__ == "__main__":
    main()

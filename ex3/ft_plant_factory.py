"""
Exercise 3 : Plant Factory
- create a program that store a large amount of data
from different plants

This program will demonstrate how to:
- use an existing Class in Python
- create some function in a class
- show the data with a iteration function
"""


from typing import List


class Plant:
    def __init__(self, name: str, height: int, age_days: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age_days

    """function to show the data of the created plant"""
    def get_creation_info(self) -> str:
        return (f"{self.name} ({self.height}cm, {self.age_days} days)")


def main() -> None:

    plants: List[Plant] = [
        Plant("Rose", 25, 30),
        Plant("Oak", 200, 365),
        Plant("Cactus", 5, 90),
        Plant("Sunflower", 80, 45),
        Plant("Fern", 15, 120)
    ]

    print("=== Plant Factory Output ===")
    for plant in plants:
        print(f"Created: {plant.get_creation_info()}")

    print(f"\nTotal plants created: {len(plants)}")


if __name__ == "__main__":
    main()

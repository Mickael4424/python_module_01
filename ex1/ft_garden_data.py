"""
Exercise 1 : Garden Data Organizer
- create a program that manage data of different plants
and display their information.

This program will demonstrate how to:
- create Class in Python
- create a function to display an object of a class
"""


from typing import List


class Plant:

    """ Create a blueprint Plant class to store the plant information """
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    """ Return plant information """
    def get_info(self) -> str:
        return (f"{self.name}: {self.height}cm, {self.age} days old")


def main() -> None:

    """ Add the plant information in a blueprint class """
    """ Each plant will be store in a list """
    plants: List[Plant] = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120)
    ]

    """ Print the plant information with the show function """
    print("=== Garden Plant Registry ===")
    for plant in plants:
        print(f"{plant.get_info()}")


if __name__ == "__main__":
    main()

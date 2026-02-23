"""
Exercise 5 : Specialized Plant Types
- create a program that store and display a large amount of data
from different plants (common characteristics). Each type
of plants has also some unique characteristics.

This program will demonstrate how to:
- use an existing Class in Python
- create and use parent Class and child Class
- create a function for a child Class
- use isinstance (check if a variable is part of a Class)
"""


from typing import List


class Plant:
    """Base class for all plants"""
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    """ Specialized class for flowering plants """
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> str:
        """ method to show the message blooming """
        return (f"{self.name} is blooming beautifully!")


class Tree(Plant):
    """ Specialized class for trees """
    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> str:
        """ method to calculate and show the shade coverage """
        shade_coverage = (self.height * 0.1) + (self.trunk_diameter * 2)
        return (f"{self.name} provides {shade_coverage:.0f} "
                f"square meters of shade")


class Vegetable(Plant):
    """ Specialized class for vegetables """
    def __init__(self, name: str, height: int, age: int, harvest_season: str,
                 nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


def main() -> None:
    """ Create instance of each plant type """
    plants: List[Plant] = [
        Flower("Rose", 25, 30, "red"),
        Flower("Lavender", 35, 120, "purple"),
        Tree("Oak", 500, 1825, 50),
        Tree("Coconut", 1000, 2500, 70),
        Vegetable("Tomato", 80, 90, "summer", "vitamin C"),
        Vegetable("Cucumber", 50, 60, "summer", "vitamin K")
    ]

    print("=== Garden Plant Types ===")

    for plant in plants:
        if isinstance(plant, Flower):
            print(f"\n{plant.name} (Flower): {plant.height}cm, "
                  f"{plant.age} days, {plant.color} color")
            print(plant.bloom())
        elif isinstance(plant, Tree):
            print(f"\n{plant.name} (Tree): {plant.height}cm, "
                  f"{plant.age} days, {plant.trunk_diameter}cm diameter")
            print(plant.produce_shade())
        elif isinstance(plant, Vegetable):
            print(f"\n{plant.name} (Vegetable): {plant.height}cm, "
                  f"{plant.age} days, {plant.harvest_season} harvest")
            print(f"{plant.name} is rich in {plant.nutritional_value}")


if __name__ == "__main__":
    main()

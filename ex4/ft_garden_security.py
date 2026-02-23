"""
Exercise 4 : Garden Security System
- create a program that protect some sensitive data

This program will demonstrate how to:
- use an existing Class in Python
- create some function in a class to protect sensitive data
- show some error message in case the height or age is negative
"""


class SecurePlant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age
        print(f"Plant created: {self.name}")

        """ Validate initial values """
        if height < 0:
            print("Warning : Initial height is negative.")
        if age < 0:
            print("Warning : Initial age is negative.")

    def set_height(self, new_height: int) -> None:
        """ Set height with validation"""
        if new_height >= 0:
            print(f"Height updated: {new_height}cm [OK]")
            self._height = new_height
        else:
            print(f"\nInvalid operation attempted: "
                  f"height {new_height}cm [REJECTED]")
            print("Security: Negative height rejected")

    def set_age(self, new_age: int) -> None:
        """ Set age with validation """
        if new_age >= 0:
            print(f"Age updated: {new_age} days [OK]")
            self._age = new_age
        else:
            print(f"\nInvalid operation attempted: "
                  f"age {new_age} days [REJECTED]")
            print("Security: Negative age rejected")

    def get_height(self) -> int:
        """ Return the updated height of the plant """
        return self._height

    def get_age(self) -> int:
        """ Return the updated age of the plant """
        return self._age


def main() -> None:

    print("=== Garden Security System ===")
    plant_1 = SecurePlant("Rose", 25, 30)
    plant_1.set_height(-55)
    plant_1.set_age(-25)

    print(f"\nCurrent plant: {plant_1.name} "
          f"({plant_1.get_height()}cm, {plant_1.get_age()} days)")


if __name__ == "__main__":
    main()

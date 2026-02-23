def main() -> None:

    """
    Exercise 0 : Planting Your First Seed
    - create a program that display a plant in my garden

    This program will demonstrate how to:
    - create variables in Python
    - use print with f-string
    - use the pattern : if __name__ == "__main__"
    """

    # Store plant information in variables
    plant_name: str = "Rose"
    plant_height: int = 25
    plant_age: int = 30

    # Display the plant information
    print("=== Welcome to My Garden ===")
    print(f"Plant: {plant_name}")
    print(f"Height: {plant_height}cm")
    print(f"Age: {plant_age} days")
    print()
    print("=== End of Program ===")



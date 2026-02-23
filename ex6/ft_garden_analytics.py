"""
Exercise 6 : Garden Analytics Platform
- create a data analytics platform that process and
analyzes garden data. Each garden has some plants from different classes.
This program shows :
* plants added
* plants growth
* plants report per garden
* number of plants added per garden and total growth per garden
* number of plants types per garden
* height checking
* scores per garden
* number of gardens managed) -> b

This program will demonstrate how to:
- use parent and child class with the inheritance policy
- user super() function
- handle the polymorphism in python
- use different types of method : static method,
class method and instance method
"""


"""
Plant class:
Plant fanily tree : Plant -> FLoweringPlant -> PrizeFlower
"""


class Plant:
    """ base class for all plants """
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height

    def get_info(self) -> str:
        return (f"{self.name}: {self.height}cm")


class FloweringPlant(Plant):
    """ flowering plant class that inherits from plant class"""

    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color = color
        self.is_blooming = False

    def bloom(self) -> None:
        self.is_blooming = True

    def get_info(self) -> str:
        info = super().get_info()
        blooming_status = " (blooming)" if self.is_blooming else ""
        return f"{info}, {self.color} flowers{blooming_status}"


class PrizeFlower(FloweringPlant):
    """ prize flower class that inherits from flowering plant class"""

    def __init__(self, name: str, height: int, color: str, prize: int) -> None:
        super().__init__(name, height, color)
        self.prize = prize

    def get_info(self) -> str:
        info = super().get_info()
        return (f"{info}, Prize points: {self.prize}")


"""
GardenManager class :
creation of a GardenManager class that can handles multiple gardens
"""


class GardenManager:

    total_gardens = 0

    def __init__(self, owner: str) -> None:
        self.owner = owner
        self.plants = []
        self.stats = self.GardenStats()
        GardenManager.total_gardens += 1

    @classmethod
    def create_garden_network(cls) -> str:
        """ method to display how many gardens are managed """
        return (f"Total gardens managed: {cls.total_gardens}")

    def add_plant(self, plant: str) -> None:
        """ method to add plant """
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.owner}'s garden")
        self.stats.add_plant(plant)

    def grow_all_plants(self, cm: int) -> None:
        """ method to grow all plants depending of the value in argument """
        print(f"\n{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.height += cm
            print(f"{plant.name} grew {cm}cm")
            self.stats.grow_all_plants(cm)

    @staticmethod
    def message_plant_in_garden() -> None:
        return ("Plants in garden:")

    def report_per_garden(self) -> None:
        """ method to display a report per garden """
        print(f"\n=== {self.owner}'s Garden Report ===")
        print(GardenManager.message_plant_in_garden())
        for plant in self.plants:
            print(f"- {plant.get_info()}")
        print(self.stats.report_per_garden())

    @staticmethod
    def global_report() -> None:
        """ method to display a global report """
        print(f"Total gardens managed: {GardenManager.total_gardens}")

    def validate_height(self) -> bool:
        """ method to check the height of all the plants added """
        for plant in self.plants:
            if plant.height < 0:
                return False
        return True

    def score_owner(self) -> int:
        """ method to define the score per garden """
        score = 0
        for plant in self.plants:
            score += plant.height
            if isinstance(plant, PrizeFlower):
                score += plant.prize * 2
        return score

    class GardenStats:

        def __init__(self) -> None:
            """ GardenStats class to display a report """
            self.total_plants = 0
            self.total_growth = 0
            self.total_regular = 0
            self.total_flowering = 0
            self.total_prize_flower = 0

        def add_plant(self, plant) -> None:
            """ method to define the number of plants per garden """
            self.total_plants += 1
            if isinstance(plant, PrizeFlower):
                self.total_prize_flower += 1
            elif isinstance(plant, FloweringPlant):
                self.total_flowering += 1
            else:
                self.total_regular += 1

        def grow_all_plants(self, cm) -> None:
            """ method to define the growth of plants per garden """
            self.total_growth += cm

        def report_per_garden(self) -> str:
            """ method to return a garden report """
            return (f"\nPlants added: {self.total_plants}, "
                    f"Total growth: {self.total_growth}cm\n"
                    f"Plant types: {self.total_regular} regular, "
                    f"{self.total_flowering} flowering, "
                    f"{self.total_prize_flower} prize flowers")


def main():

    print("=== Garden Management System Demo ===\n")
    """gardens created"""
    alice_garden = GardenManager("Alice")
    bob_garden = GardenManager("Bob")

    """ plants added """
    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)
    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    bob_garden.add_plant(sunflower)

    """ flowering plant blooming"""
    rose.bloom()
    sunflower.bloom()

    """ plants grown"""
    alice_garden.grow_all_plants(1)
    bob_garden.grow_all_plants(1)

    """ owner's garden report """
    alice_garden.report_per_garden()
    bob_garden.report_per_garden()

    """ global report """
    if (alice_garden.validate_height() & bob_garden.validate_height()):
        x = True
    else:
        x = False
    print("\nHeight validation test: ", x)
    print(f"Garden scores "
          f"- {alice_garden.owner}: {alice_garden.score_owner()}, "
          f"{bob_garden.owner}: {bob_garden.score_owner()}")
    print(f"{GardenManager.create_garden_network()}")


if __name__ == "__main__":
    main()

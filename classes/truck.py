from classes.abc_vehicle import Vehicle
from classes.engine import Engine


class Truck(Vehicle):
    def __init__(self, engine: Engine, license_plate: str, year: int) -> None:
        super().__init__(license_plate, year)
        self.engine = engine


    def calculate_annual_tax(self) -> float:
        base_tax = 5000
        age = 2024 - self.get_year()
        return int(base_tax * max(0.5, 1 - age * 0.08))
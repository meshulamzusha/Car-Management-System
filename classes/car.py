from classes.abc_vehicle import Vehicle
from classes.engine import Engine


class Car(Vehicle):
    def __init__(self, engine: Engine, license_plate: str, year: int) -> None:
        super().__init__(license_plate, year)
        self.engine = engine


    def calculate_annual_tax(self) -> float:
        base_tax = max(0, (self.engine.horsepower - 90) * 100) + 1000
        age_factor = max(0.3, 1 - (2024 - self.get_year()) * 0.05)
        return int(base_tax * age_factor)
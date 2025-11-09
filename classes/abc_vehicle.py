from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, license_plate: str, year: int) -> None:
        self.__license_plate = license_plate
        self.__year = year


    def get_license_plate(self) -> str:
        return self.__license_plate


    def get_year(self) -> int:
        return self.__year


    def set_license_plate(self, new_license_plate: str)  -> None :
        self.__license_plate = new_license_plate


    def set_year(self, new_year: int) -> None:
        self.__year = new_year


    @abstractmethod
    def calculate_annual_tax(self) -> float:
        pass
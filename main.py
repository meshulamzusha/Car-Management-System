from classes.car import Car
from classes.electric_car import ElectricCar
from classes.engine import Engine
from classes.truck import Truck

if __name__ == '__main__':
    truck_engine = Engine("Diesel", 300)
    car_engine = Engine("Gasoline", 120)
    electric_car_engine = Engine("Electric", 150)

    truck = Truck(truck_engine, "1234567", 2020)
    car = Car(car_engine, "7654321", 2022)
    electric_car = ElectricCar(electric_car_engine, "8888888", 2023)


    for vehicle in [truck, car, electric_car]:
        print(vehicle.calculate_annual_tax())


    electric_car.charge()
    electric_car.get_luxury_features()
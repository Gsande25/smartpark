from abc import ABC, abstractmethod
from datetime import datetime
from constants import VALID_VEHICLE_TYPES

class Vehicle(ABC):
    def __init__(self, vehicle_id, license_plate, length, width, parking_space=None, entry_time=None):
        self.vehicle_id = vehicle_id
        self.license_plate = license_plate
        self.length = length
        self.width = width
        self.size = self.length * self.width
        self.parking_space = parking_space
        self.entry_time = entry_time or datetime.now()

    def calculate_size(self):
        self.size = self.length * self.width
        return self.size

    def get_vehicle_info(self):
        return (f"License plate: {self.license_plate} | Vehicle type: {self.get_vehicle_type()} | Size: {self.size:.2f} m^2")

    @abstractmethod
    def get_vehicle_type(self):
        pass

class Motorcycle(Vehicle):
    hourly_rate = 2000

    def get_vehicle_type(self):
        return VALID_VEHICLE_TYPES[0]

class Car(Vehicle):
    hourly_rate = 5000

    def get_vehicle_type(self):
        return VALID_VEHICLE_TYPES[1]

class Truck(Vehicle):
    hourly_rate = 10000

    def get_vehicle_type(self):
        return VALID_VEHICLE_TYPES[2]
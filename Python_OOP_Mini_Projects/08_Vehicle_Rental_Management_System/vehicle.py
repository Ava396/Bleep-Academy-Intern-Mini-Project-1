from abc import ABC, abstractmethod


class Vehicle(ABC):

    def __init__(self, vehicle_id, brand):
        self._vehicle_id = vehicle_id
        self._brand = brand

    def get_vehicle_id(self):
        return self._vehicle_id

    def get_brand(self):
        return self._brand

    def set_brand(self, brand):
        self._brand = brand

    @abstractmethod
    def display_details(self):
        pass
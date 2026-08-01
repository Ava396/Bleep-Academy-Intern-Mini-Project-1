from car import Car


class RentalManager:

    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):

        if self.search_vehicle(vehicle.get_vehicle_id()):
            print("Vehicle ID already exists.")
            return

        self.vehicles.append(vehicle)
        print("Vehicle added successfully!")

    def search_vehicle(self, vehicle_id):

        for vehicle in self.vehicles:
            if vehicle.get_vehicle_id() == vehicle_id:
                return vehicle

        return None

    def display_vehicles(self):

        if not self.vehicles:
            print("No vehicles found.")
            return

        for vehicle in self.vehicles:
            vehicle.display_details()

    def rent_vehicle(self, vehicle_id):

        vehicle = self.search_vehicle(vehicle_id)

        if vehicle:
            vehicle.rent_vehicle()
        else:
            print("Vehicle not found.")

    def return_vehicle(self, vehicle_id):

        vehicle = self.search_vehicle(vehicle_id)

        if vehicle:
            vehicle.return_vehicle()
        else:
            print("Vehicle not found.")

    def delete_vehicle(self, vehicle_id):

        vehicle = self.search_vehicle(vehicle_id)

        if vehicle:
            self.vehicles.remove(vehicle)
            print("Vehicle deleted successfully!")
        else:
            print("Vehicle not found.")
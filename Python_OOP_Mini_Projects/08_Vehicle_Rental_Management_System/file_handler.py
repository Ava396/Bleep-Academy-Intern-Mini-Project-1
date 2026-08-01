import csv
import os
from car import Car


class FileHandler:

    FILE_NAME = "vehicles.csv"

    @staticmethod
    def save_vehicles(vehicles):

        try:
            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Vehicle ID",
                    "Brand",
                    "Model",
                    "Rent Per Day"
                ])

                for vehicle in vehicles:

                    writer.writerow([
                        vehicle.get_vehicle_id(),
                        vehicle.get_brand(),
                        vehicle.get_model(),
                        vehicle.get_rent_per_day()
                    ])

            print("Vehicle records saved successfully!")

        except Exception as e:
            print("Error:", e)

    @staticmethod
    def load_vehicles():

        vehicles = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return vehicles

        try:
            with open(FileHandler.FILE_NAME, "r", encoding="utf-8") as file:

                reader = csv.reader(file)

                next(reader, None)

                for row in reader:

                    if len(row) != 4:
                        continue

                    vehicles.append(
                        Car(
                            row[0],
                            row[1],
                            row[2],
                            float(row[3])
                        )
                    )

        except Exception as e:
            print("Error:", e)

        return vehicles
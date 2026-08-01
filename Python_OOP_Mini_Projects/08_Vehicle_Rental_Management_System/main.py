from car import Car
from rental_manager import RentalManager
from file_handler import FileHandler


def main():

    manager = RentalManager()
    manager.vehicles = FileHandler.load_vehicles()

    while True:

        print("\n===== Vehicle Rental Management System =====")
        print("1. Add Vehicle")
        print("2. Display Vehicles")
        print("3. Rent Vehicle")
        print("4. Return Vehicle")
        print("5. Delete Vehicle")
        print("6. Save Records")
        print("7. Exit")

        try:

            choice = int(input("Enter Choice: "))

            if choice == 1:

                vehicle = Car(
                    input("Vehicle ID: "),
                    input("Brand: "),
                    input("Model: "),
                    float(input("Rent Per Day: "))
                )

                manager.add_vehicle(vehicle)

            elif choice == 2:

                manager.display_vehicles()

            elif choice == 3:

                manager.rent_vehicle(
                    input("Vehicle ID: ")
                )

            elif choice == 4:

                manager.return_vehicle(
                    input("Vehicle ID: ")
                )

            elif choice == 5:

                manager.delete_vehicle(
                    input("Vehicle ID: ")
                )

            elif choice == 6:

                FileHandler.save_vehicles(
                    manager.vehicles
                )

            elif choice == 7:

                FileHandler.save_vehicles(
                    manager.vehicles
                )

                print("Thank you!")
                break

            else:

                print("Invalid choice.")

        except ValueError:

            print("Invalid input.")

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    main()
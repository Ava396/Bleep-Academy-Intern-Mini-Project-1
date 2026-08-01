from inpatient import InPatient
from hospital_manager import HospitalManager
from file_handler import FileHandler


def main():

    manager = HospitalManager()

    manager.patients = FileHandler.load_patients()

    while True:

        print("\n===== Hospital Patient Record System =====")
        print("1. Add Patient")
        print("2. Display Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Save Records")
        print("7. Exit")

        try:

            choice = int(input("Enter Choice: "))

            if choice == 1:

                patient = InPatient(
                    input("Patient ID: "),
                    input("Patient Name: "),
                    input("Disease: "),
                    int(input("Age: "))
                )

                manager.add_patient(patient)

            elif choice == 2:

                manager.display_patients()

            elif choice == 3:

                patient = manager.search_patient(
                    input("Patient ID: ")
                )

                if patient:
                    patient.display_details()
                else:
                    print("Patient not found.")

            elif choice == 4:

                manager.update_patient(
                    input("Patient ID: "),
                    input("New Name: "),
                    input("New Disease: "),
                    int(input("New Age: "))
                )

            elif choice == 5:

                manager.delete_patient(
                    input("Patient ID: ")
                )

            elif choice == 6:

                FileHandler.save_patients(
                    manager.patients
                )

            elif choice == 7:

                FileHandler.save_patients(
                    manager.patients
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
import csv
import os
from inpatient import InPatient


class FileHandler:

    FILE_NAME = "patients.csv"

    @staticmethod
    def save_patients(patients):

        try:
            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Patient ID",
                    "Name",
                    "Disease",
                    "Age"
                ])

                for patient in patients:

                    writer.writerow([
                        patient.get_patient_id(),
                        patient.get_name(),
                        patient.get_disease(),
                        patient.get_age()
                    ])

            print("Patient records saved successfully!")

        except Exception as e:
            print("Error:", e)

    @staticmethod
    def load_patients():

        patients = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return patients

        try:

            with open(FileHandler.FILE_NAME, "r", encoding="utf-8") as file:

                reader = csv.reader(file)

                next(reader, None)

                for row in reader:

                    if len(row) != 4:
                        continue

                    patients.append(
                        InPatient(
                            row[0],
                            row[1],
                            row[2],
                            int(row[3])
                        )
                    )

        except Exception as e:
            print("Error:", e)

        return patients
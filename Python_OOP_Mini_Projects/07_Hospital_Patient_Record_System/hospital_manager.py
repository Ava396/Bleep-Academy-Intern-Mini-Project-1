from inpatient import InPatient


class HospitalManager:

    def __init__(self):
        self.patients = []

    def add_patient(self, patient):
        if self.search_patient(patient.get_patient_id()):
            print("Patient ID already exists.")
            return

        self.patients.append(patient)
        print("Patient added successfully!")

    def search_patient(self, patient_id):
        for patient in self.patients:
            if patient.get_patient_id() == patient_id:
                return patient
        return None

    def display_patients(self):
        if not self.patients:
            print("No patient records found.")
            return

        for patient in self.patients:
            patient.display_details()

    def update_patient(self, patient_id, name, disease, age):
        patient = self.search_patient(patient_id)

        if patient:
            patient.set_name(name)
            patient.set_disease(disease)
            patient.set_age(age)
            print("Patient updated successfully!")
        else:
            print("Patient not found.")

    def delete_patient(self, patient_id):
        patient = self.search_patient(patient_id)

        if patient:
            self.patients.remove(patient)
            print("Patient deleted successfully!")
        else:
            print("Patient not found.")
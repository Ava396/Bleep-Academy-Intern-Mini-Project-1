from patient import Patient


class InPatient(Patient):

    def __init__(self, patient_id, name, disease, age):
        super().__init__(patient_id, name)
        self.__disease = disease
        self.__age = int(age)

    def get_disease(self):
        return self.__disease

    def get_age(self):
        return self.__age

    def set_disease(self, disease):
        self.__disease = disease

    def set_age(self, age):
        self.__age = int(age)

    def display_details(self):
        print("-" * 40)
        print(f"Patient ID : {self.get_patient_id()}")
        print(f"Name       : {self.get_name()}")
        print(f"Disease    : {self.__disease}")
        print(f"Age        : {self.__age}")
        print("-" * 40)
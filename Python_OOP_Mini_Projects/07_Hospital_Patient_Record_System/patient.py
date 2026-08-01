from abc import ABC, abstractmethod


class Patient(ABC):

    def __init__(self, patient_id, name):
        self._patient_id = patient_id
        self._name = name

    def get_patient_id(self):
        return self._patient_id

    def get_name(self):
        return self._name

    def set_name(self, name):
        self._name = name

    @abstractmethod
    def display_details(self):
        pass
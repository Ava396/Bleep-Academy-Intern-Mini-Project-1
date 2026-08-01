from vehicle import Vehicle


class Car(Vehicle):

    def __init__(self, vehicle_id, brand, model, rent_per_day):
        super().__init__(vehicle_id, brand)
        self.__model = model
        self.__rent_per_day = float(rent_per_day)
        self.__available = True

    def get_model(self):
        return self.__model

    def get_rent_per_day(self):
        return self.__rent_per_day

    def is_available(self):
        return self.__available

    def set_model(self, model):
        self.__model = model

    def set_rent_per_day(self, rent):
        self.__rent_per_day = float(rent)

    def rent_vehicle(self):
        if self.__available:
            self.__available = False
            print("Vehicle rented successfully!")
        else:
            print("Vehicle is already rented.")

    def return_vehicle(self):
        self.__available = True
        print("Vehicle returned successfully!")

    def display_details(self):
        print("-" * 45)
        print(f"Vehicle ID : {self.get_vehicle_id()}")
        print(f"Brand      : {self.get_brand()}")
        print(f"Model      : {self.__model}")
        print(f"Rent/Day   : ₹{self.__rent_per_day:.2f}")
        print(f"Available  : {'Yes' if self.__available else 'No'}")
        print("-" * 45)
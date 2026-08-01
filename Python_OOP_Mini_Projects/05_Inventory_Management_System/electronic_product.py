from product import Product


class ElectronicProduct(Product):

    def __init__(self, product_id, name, price, quantity):
        super().__init__(product_id, name)
        self.__price = float(price)
        self.__quantity = int(quantity)

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def set_price(self, price):
        self.__price = float(price)

    def set_quantity(self, quantity):
        self.__quantity = int(quantity)

    def display_details(self):
        print("-" * 45)
        print(f"Product ID : {self.get_product_id()}")
        print(f"Name       : {self.get_name()}")
        print(f"Price      : ₹{self.__price:.2f}")
        print(f"Quantity   : {self.__quantity}")
        print("-" * 45)
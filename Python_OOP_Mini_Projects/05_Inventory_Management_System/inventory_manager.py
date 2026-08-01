from electronic_product import ElectronicProduct


class InventoryManager:

    def __init__(self):
        self.products = []

    def add_product(self, product):

        if self.search_product(product.get_product_id()):
            print("Product ID already exists.")
            return

        self.products.append(product)
        print("Product added successfully!")

    def search_product(self, product_id):

        for product in self.products:
            if product.get_product_id() == product_id:
                return product

        return None

    def display_products(self):

        if not self.products:
            print("No products found.")
            return

        for product in self.products:
            product.display_details()

    def update_product(self, product_id, name, price, quantity):

        product = self.search_product(product_id)

        if product:
            product.set_name(name)
            product.set_price(price)
            product.set_quantity(quantity)
            print("Product updated successfully!")
        else:
            print("Product not found.")

    def delete_product(self, product_id):

        product = self.search_product(product_id)

        if product:
            self.products.remove(product)
            print("Product deleted successfully!")
        else:
            print("Product not found.")
import csv
import os
from electronic_product import ElectronicProduct


class FileHandler:

    FILE_NAME = "products.csv"

    @staticmethod
    def save_products(products):

        try:
            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Product ID",
                    "Name",
                    "Price",
                    "Quantity"
                ])

                for product in products:

                    writer.writerow([
                        product.get_product_id(),
                        product.get_name(),
                        product.get_price(),
                        product.get_quantity()
                    ])

            print("Products saved successfully!")

        except Exception as e:
            print("Error:", e)

    @staticmethod
    def load_products():

        products = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return products

        try:

            with open(FileHandler.FILE_NAME, "r", encoding="utf-8") as file:

                reader = csv.reader(file)

                next(reader, None)

                for row in reader:

                    if len(row) != 4:
                        continue

                    products.append(
                        ElectronicProduct(
                            row[0],
                            row[1],
                            float(row[2]),
                            int(row[3])
                        )
                    )

        except Exception as e:
            print("Error:", e)

        return products
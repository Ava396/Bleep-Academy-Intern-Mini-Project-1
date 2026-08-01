from electronic_product import ElectronicProduct
from inventory_manager import InventoryManager
from file_handler import FileHandler


def main():

    manager = InventoryManager()

    manager.products = FileHandler.load_products()

    while True:

        print("\n===== Inventory Management System =====")
        print("1. Add Product")
        print("2. Display Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Save Products")
        print("7. Exit")

        try:

            choice = int(input("Enter choice: "))

            if choice == 1:

                product = ElectronicProduct(
                    input("Product ID: "),
                    input("Product Name: "),
                    float(input("Price: ")),
                    int(input("Quantity: "))
                )

                manager.add_product(product)

            elif choice == 2:

                manager.display_products()

            elif choice == 3:

                product = manager.search_product(
                    input("Product ID: ")
                )

                if product:
                    product.display_details()
                else:
                    print("Product not found.")

            elif choice == 4:

                manager.update_product(
                    input("Product ID: "),
                    input("New Name: "),
                    float(input("New Price: ")),
                    int(input("New Quantity: "))
                )

            elif choice == 5:

                manager.delete_product(
                    input("Product ID: ")
                )

            elif choice == 6:

                FileHandler.save_products(
                    manager.products
                )

            elif choice == 7:

                FileHandler.save_products(
                    manager.products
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
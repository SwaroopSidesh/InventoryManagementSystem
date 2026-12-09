from inventory import (
    add_product,
    view_products,
    search_product,
    update_product,
    stock_in,
    stock_out,
    inventory_report,
    transaction_history
)


# MAIN PROGRAM

def main():

    while True:

        print("\n")
        print("=" * 45)
        print("       INVENTORY MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add Product")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Update Product Details")
        print("5. Stock In")
        print("6. Stock Out")
        print("7. Inventory Report")
        print("8. Transaction History")
        print("9. Exit")

        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_product()

        elif choice == "2":
            view_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            update_product()

        elif choice == "5":
            stock_in()

        elif choice == "6":
            stock_out()

        elif choice == "7":
            inventory_report()

        elif choice == "8":
            transaction_history()

        elif choice == "9":
            print("Thank you for using Inventory Management System!")
            break

        else:
            print("Invalid choice! Please select 1 to 9.")


# START APPLICATION

if __name__ == "__main__":

    main()

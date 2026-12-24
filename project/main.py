from exceptions import InventoryError
from inventory import Inventory


def read_int(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("  Please enter a whole number.")


def read_float(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("  Please enter a number.")


def pause():
    input("\nPress Enter to continue...")


# ---------- printing ----------
def show_products(products):
    if len(products) == 0:
        print("  (no products)")
        return
    for product in products:
        print("  " + product.get_info())


def show_suppliers(suppliers):
    if len(suppliers) == 0:
        print("  (no suppliers)")
        return
    for supplier in suppliers:
        print("  " + supplier.get_info())


# ---------- menu actions ----------
def add_product(inv):
    print("\n--- Add Product ---")
    show_suppliers(inv.get_suppliers())
    name = input("Name: ")
    category = input("Category: ")
    price = read_float("Price: ")
    quantity = read_int("Starting quantity: ")
    supplier_id = input("Supplier ID: ")
    min_stock = read_int("Low-stock level (e.g. 5): ")
    expiry = input("Expiry date YYYY-MM-DD (Enter if none): ")
    product = inv.add_product(
        name, category, price, quantity, supplier_id, min_stock, expiry
    )
    print("Added: " + product.get_info())


def update_product(inv):
    print("\n--- Update Product (press Enter to keep old value) ---")
    product_id = input("Product ID: ")
    inv.find_product(product_id)  # check it exists first
    name = input("New name: ")
    category = input("New category: ")
    price_text = input("New price: ")
    supplier_id = input("New supplier ID: ")
    price = None
    if price_text != "":
        price = float(price_text)
    inv.update_product(product_id, name, category, price, supplier_id)
    print("Updated.")


def delete_product(inv):
    product_id = input("Product ID to delete: ")
    inv.delete_product(product_id)
    print("Deleted.")


def manage_quantity(inv):
    print("\n--- Manage Quantity (set exact stock after a stock count) ---")
    product = inv.find_product(input("Product ID: "))
    print("Current: " + product.get_info())
    product.quantity = read_int("New quantity: ")
    inv.save_all()
    print("Quantity updated.")


def search_products(inv):
    keyword = input("Search name or category: ")
    show_products(inv.search_products(keyword))


def record_purchase(inv):
    print("\n--- Record Purchase (buy stock from supplier) ---")
    show_products(inv.get_products())
    product_id = input("Product ID: ")
    quantity = read_int("Quantity bought: ")
    unit_price = read_float("Buying price per unit: ")
    purchase = inv.record_purchase(product_id, quantity, unit_price)
    print("Saved: " + purchase.get_info())


def record_sale(inv):
    print("\n--- Record Sale ---")
    show_products(inv.get_products())
    product_id = input("Product ID: ")
    quantity = read_int("Quantity sold: ")
    customer = input("Customer name (Enter = walk-in): ")
    sale = inv.record_sale(product_id, quantity, customer)
    print("Saved: " + sale.get_info())


def supplier_menu(inv):
    print("\n--- Supplier Menu ---")
    print("1. Add   2. Update   3. Delete   4. List")
    choice = input("Choose: ")
    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        address = input("Address: ")
        supplier = inv.add_supplier(name, phone, email, address)
        print("Added: " + supplier.get_info())
    elif choice == "2":
        supplier_id = input("Supplier ID: ")
        inv.find_supplier(supplier_id)
        print("(press Enter to keep old value)")
        name = input("New name: ")
        phone = input("New phone: ")
        email = input("New email: ")
        address = input("New address: ")
        inv.update_supplier(supplier_id, name, phone, email, address)
        print("Updated.")
    elif choice == "3":
        inv.delete_supplier(input("Supplier ID: "))
        print("Deleted.")
    elif choice == "4":
        show_suppliers(inv.get_suppliers())
    else:
        print("Invalid choice.")


def stock_report(inv):
    rows = inv.generate_stock_report()
    print("\n--- Stock Report ---")
    print(
        "  "
        + "ID".ljust(6)
        + "Name".ljust(22)
        + "Qty".rjust(5)
        + "Price".rjust(10)
        + "Value".rjust(12)
        + "  Status"
    )
    total = 0
    for row in rows:
        print(
            "  "
            + row["product_id"].ljust(6)
            + row["name"][:20].ljust(22)
            + str(row["quantity"]).rjust(5)
            + format(row["price"], ".2f").rjust(10)
            + format(row["stock_value"], ".2f").rjust(12)
            + "  "
            + row["status"]
        )
        total = total + row["stock_value"]
    print("  Total stock value: $" + format(total, ".2f"))
    print("  (saved to data/stock_report.csv)")


def history(inv):
    print("\n--- Purchases ---")
    for purchase in inv.get_purchases():
        print("  " + purchase.get_info())
    print("\n--- Sales ---")
    for sale in inv.get_sales():
        print("  " + sale.get_info())


def main():
    inv = Inventory("data")
    while True:
        print("\n===== INVENTORY & STOCK MANAGEMENT =====")
        print(" 1. Add product          7. Record purchase")
        print(" 2. Update product       8. Record sale")
        print(" 3. Delete product       9. Suppliers")
        print(" 4. List products       10. Stock report")
        print(" 5. Search products     11. Low-stock alert")
        print(" 6. Manage quantity     12. Purchase/sale history")
        print(" 0. Exit")
        choice = input("Choose: ")
        if choice == "0":
            print("Goodbye!")
            break
        try:
            match choice:
                case "1":
                    add_product(inv)
                case "2":
                    update_product(inv)
                case "3":
                    delete_product(inv)
                case "4":
                    show_products(inv.get_products())
                case "5":
                    search_products(inv)
                case "6":
                    manage_quantity(inv)
                case "7":
                    record_purchase(inv)
                case "8":
                    record_sale(inv)
                case "9":
                    supplier_menu(inv)
                case "10":
                    stock_report(inv)
                case "11":
                    show_products(inv.low_stock_products())
                case "12":
                    history(inv)
                case _:
                    print("Invalid choice.")
        except InventoryError as error:  # our own errors
            print("Error: " + str(error))
        except ValueError:  # e.g. bad number typed
            print("Error: please enter a valid number.")
        finally:
            pause()


main()

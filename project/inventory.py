from datetime import datetime

from exceptions import NotFoundError, InvalidInputError
from file_handler import FileHandler
from product import Product, PerishableProduct
from supplier import Supplier
from transaction import Purchase, Sale


class Inventory:
    def __init__(self, folder="data"):
        self._file_handler = FileHandler(folder)
        self._products = []
        self._suppliers = []
        self._purchases = []
        self._sales = []
        self.load_all()

    def _next_id(self, prefix, items):
        biggest = 0
        for item in items:
            number = int(item.id[len(prefix):])
            if number > biggest:
                biggest = number
        return prefix + str(biggest + 1).zfill(3)

    @staticmethod
    def now():
        return datetime.now().strftime("%Y-%m-%d %H:%M")

    def load_all(self):
        for row in self._file_handler.read_csv("suppliers.csv"):
            self._suppliers.append(Supplier.from_row(row))
        for row in self._file_handler.read_csv("products.csv"):
            if row["expiry_date"] != "":
                self._products.append(PerishableProduct.from_row(row))
            else:
                self._products.append(Product.from_row(row))
        for row in self._file_handler.read_csv("purchases.csv"):
            self._purchases.append(Purchase.from_row(row))
        for row in self._file_handler.read_csv("sales.csv"):
            self._sales.append(Sale.from_row(row))

    def save_all(self):
        fh = self._file_handler
        fh.write_csv("suppliers.csv", Supplier.FIELDS, [s.to_row() for s in self._suppliers])
        fh.write_csv("products.csv", Product.FIELDS, [p.to_row() for p in self._products])
        fh.write_csv("purchases.csv", Purchase.FIELDS, [p.to_row() for p in self._purchases])
        fh.write_csv("sales.csv", Sale.FIELDS, [s.to_row() for s in self._sales])

### Supplier   
    def add_supplier(self, name, phone, email, address):
        if name.strip() == "":
            raise InvalidInputError("Supplier name cannot be empty.")
        supplier = Supplier(self._next_id("S", self._suppliers), name.strip(),
                            phone.strip(), email.strip(), address.strip())
        self._suppliers.append(supplier)
        self.save_all()
        return supplier

    def find_supplier(self, supplier_id):
        for supplier in self._suppliers:
            if supplier.id == supplier_id.upper():
                return supplier
        raise NotFoundError("Supplier " + supplier_id + " not found.")

    def update_supplier(self, supplier_id, name, phone, email, address):
        supplier = self.find_supplier(supplier_id)
        if name != "":
            supplier.name = name
        if phone != "":
            supplier.phone = phone
        if email != "":
            supplier.email = email
        if address != "":
            supplier.address = address
        self.save_all()

    def delete_supplier(self, supplier_id):
        supplier = self.find_supplier(supplier_id)
        for product in self._products:
            if product.supplier_id == supplier.id:
                raise InvalidInputError("Supplier is used by product " + product.id +
                                        ". Change or delete that product first.")
        self._suppliers.remove(supplier)
        self.save_all()

    def get_suppliers(self):
        return self._suppliers

### Product 
    def add_product(self, name, category, price, quantity, supplier_id,
                    min_stock=5, expiry_date=""):
        supplier = self.find_supplier(supplier_id)      # supplier must exist
        product_id = self._next_id("P", self._products)
        if expiry_date == "":
            product = Product(product_id, name.strip(), category.strip(), price,
                              quantity, supplier.id, min_stock)
        else:
            product = PerishableProduct(product_id, name.strip(), category.strip(),
                                        price, quantity, supplier.id, expiry_date, min_stock)
        self._products.append(product)
        self.save_all()
        return product

    def find_product(self, product_id):
        for product in self._products:
            if product.id == product_id.upper():
                return product
        raise NotFoundError("Product " + product_id + " not found.")

    def update_product(self, product_id, name, category, price, supplier_id):
        """Empty text / None means 'keep the old value'."""
        product = self.find_product(product_id)
        if name != "":
            product.name = name
        if category != "":
            product.category = category
        if price is not None:
            product.price = price
        if supplier_id != "":
            product.supplier_id = self.find_supplier(supplier_id).id
        self.save_all()

    def delete_product(self, product_id):
        product = self.find_product(product_id)
        self._products.remove(product)
        self.save_all()

    def get_products(self):
        return self._products

    def search_products(self, keyword):
        found = []
        for product in self._products:
            if keyword.lower() in product.name.lower() or keyword.lower() in product.category.lower():
                found.append(product)
        return found

    # ---------------- purchases and sales ----------------
    def record_purchase(self, product_id, quantity, unit_price):
        product = self.find_product(product_id)
        product.add_stock(quantity)                      # stock goes UP
        purchase = Purchase(self._next_id("PU", self._purchases), product.id,
                            quantity, unit_price, self.now(), product.supplier_id)
        self._purchases.append(purchase)
        self.save_all()
        return purchase

    def record_sale(self, product_id, quantity, customer):
        product = self.find_product(product_id)
        product.remove_stock(quantity)                   # stock goes DOWN (may raise error)
        if customer.strip() == "":
            customer = "Walk-in"
        sale = Sale(self._next_id("SA", self._sales), product.id,
                    quantity, product.price, self.now(), customer.strip())
        self._sales.append(sale)
        self.save_all()
        return sale

    def get_purchases(self):
        return self._purchases

    def get_sales(self):
        return self._sales

    # ---------------- reports ----------------
    def low_stock_products(self):
        result = []
        for product in self._products:
            if product.is_low_stock():
                result.append(product)
        return result

    def generate_stock_report(self):
        """Returns the report rows and also saves them to data/stock_report.csv"""
        rows = []
        for product in self._products:
            rows.append({
                "product_id": product.id,
                "name": product.name,
                "category": product.category,
                "quantity": product.quantity,
                "price": product.price,
                "stock_value": product.stock_value(),
                "status": product.get_status(),
            })
        fields = ["product_id", "name", "category", "quantity", "price",
                  "stock_value", "status"]
        self._file_handler.write_csv("stock_report.csv", fields, rows)
        return rows

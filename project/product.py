"""Product and PerishableProduct classes."""
from datetime import datetime

from base import BaseEntity
from exceptions import InvalidInputError, InsufficientStockError


class Product(BaseEntity):
    # Class attribute: same for all products, also used as CSV header
    FIELDS = ["product_id", "name", "category", "price", "quantity",
              "min_stock", "supplier_id", "expiry_date"]

    def __init__(self, product_id, name, category, price, quantity,
                 supplier_id, min_stock=5):
        super().__init__(product_id)
        self._name = name
        self._category = category
        self._supplier_id = supplier_id
        self._min_stock = min_stock
        self.price = price
        self.quantity = quantity
        
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value.strip() == "":
            raise InvalidInputError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        self._category = value.strip()

    @property
    def supplier_id(self):
        return self._supplier_id

    @supplier_id.setter
    def supplier_id(self, value):
        self._supplier_id = value

    @property
    def min_stock(self):
        return self._min_stock

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not Product.is_valid_price(value):
            raise InvalidInputError("Price must be 0 or more.")
        self._price = value

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise InvalidInputError("Quantity cannot be negative.")
        self._quantity = value

    def add_stock(self, amount):
        if amount <= 0:
            raise InvalidInputError("Amount must be greater than 0.")
        self._quantity = self._quantity + amount

    def remove_stock(self, amount):
        if amount <= 0:
            raise InvalidInputError("Amount must be greater than 0.")
        if amount > self._quantity:
            raise InsufficientStockError(
                "Only " + str(self._quantity) + " of '" + self._name + "' in stock.")
        self._quantity = self._quantity - amount

    def stock_value(self):
        return self._price * self._quantity

    def is_low_stock(self):
        return self._quantity <= self._min_stock

    def get_status(self):
        if self._quantity == 0:
            return "OUT OF STOCK"
        elif self.is_low_stock():
            return "LOW"
        else:
            return "OK"

    def to_row(self):
        return {
            "product_id": self._id,
            "name": self._name,
            "category": self._category,
            "price": self._price,
            "quantity": self._quantity,
            "min_stock": self._min_stock,
            "supplier_id": self._supplier_id,
            "expiry_date": "",
        }

    def get_info(self):
        return (self._id + " | " + self._name + " | " + self._category +
                " | $" + format(self._price, ".2f") + " | qty: " + str(self._quantity) +
                " | supplier: " + self._supplier_id)

    @classmethod
    def from_row(cls, row):
        return cls(row["product_id"], row["name"], row["category"], # Class method: create a Product from a CSV row 
                   float(row["price"]), int(row["quantity"]),
                   row["supplier_id"], int(row["min_stock"]))


    @staticmethod
    def is_valid_price(price):
        return price >= 0


class PerishableProduct(Product):
    """Child class: a product that has an expiry date (milk, medicine...)."""

    def __init__(self, product_id, name, category, price, quantity,
                 supplier_id, expiry_date, min_stock=5):
        super().__init__(product_id, name, category, price, quantity,
                         supplier_id, min_stock)
        self._expiry_date = expiry_date          # format YYYY-MM-DD

    @property
    def expiry_date(self):
        return self._expiry_date

    def is_expired(self):
        today = datetime.now().strftime("%Y-%m-%d")
        return self._expiry_date < today

  
    def get_status(self):
        if self.is_expired():
            return "EXPIRED"
        return super().get_status()

    def to_row(self):
        row = super().to_row()
        row["expiry_date"] = self._expiry_date
        return row

    def get_info(self):
        return super().get_info() + " | expires: " + self._expiry_date

    @classmethod
    def from_row(cls, row):
        return cls(row["product_id"], row["name"], row["category"],
                   float(row["price"]), int(row["quantity"]),
                   row["supplier_id"], row["expiry_date"], int(row["min_stock"]))

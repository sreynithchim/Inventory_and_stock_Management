from abc import abstractmethod
from base import BaseEntity


class Transaction(BaseEntity):
    FIELDS = ["transaction_id", "product_id", "quantity", "unit_price",
              "total", "date", "party"]

    def __init__(self, transaction_id, product_id, quantity, unit_price, date, party):
        super().__init__(transaction_id)
        self._product_id = product_id
        self._quantity = quantity
        self._unit_price = unit_price
        self._date = date
        self._party = party        # supplier ID (purchase) or customer name (sale)

    @property
    def product_id(self):
        return self._product_id

    @property
    def quantity(self):
        return self._quantity

    @property
    def unit_price(self):
        return self._unit_price

    @property
    def date(self):
        return self._date

    @property
    def party(self):
        return self._party

    def total_amount(self):
        return self._quantity * self._unit_price

    @abstractmethod
    def get_type(self):
        """Each child class must say if it is a Purchase or a Sale."""
        pass

    def to_row(self):
        return {"transaction_id": self._id, "product_id": self._product_id,
                "quantity": self._quantity, "unit_price": self._unit_price,
                "total": self.total_amount(), "date": self._date,
                "party": self._party}

    @classmethod
    def from_row(cls, row):
        # cls is Purchase or Sale, so this works for both children
        return cls(row["transaction_id"], row["product_id"], int(row["quantity"]),
                   float(row["unit_price"]), row["date"], row["party"])


class Purchase(Transaction):
    def get_type(self):
        return "Purchase"

    # Polymorphism: same method name, different text
    def get_info(self):
        return (self._id + " | PURCHASE | " + self._product_id + " x" + str(self._quantity) +
                " @ $" + format(self._unit_price, ".2f") + " = $" +
                format(self.total_amount(), ".2f") + " | from supplier " +
                self._party + " | " + self._date)


class Sale(Transaction):
    def get_type(self):
        return "Sale"

    def get_info(self):
        return (self._id + " | SALE     | " + self._product_id + " x" + str(self._quantity) +
                " @ $" + format(self._unit_price, ".2f") + " = $" +
                format(self.total_amount(), ".2f") + " | customer " +
                self._party + " | " + self._date)

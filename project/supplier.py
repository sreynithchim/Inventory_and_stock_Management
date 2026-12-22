
from base import BaseEntity
from exceptions import InvalidInputError


class Supplier(BaseEntity):
    FIELDS = ["supplier_id", "name", "phone", "email", "address"]

    def __init__(self, supplier_id, name, phone, email, address):
        super().__init__(supplier_id)
        self._name = name
        self._phone = phone
        self._email = email
        self._address = address

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value.strip() == "":
            raise InvalidInputError("Supplier name cannot be empty.")
        self._name = value.strip()

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value.strip()

    @property
    def address(self):
        return self._address

    @address.setter
    def address(self, value):
        self._address = value.strip()

    def to_row(self):
        return {"supplier_id": self._id, "name": self._name, "phone": self._phone,
                "email": self._email, "address": self._address}

    def get_info(self):
        return (self._id + " | " + self._name + " | " + self._phone +
                " | " + self._email + " | " + self._address)

    @classmethod
    def from_row(cls, row):
        return cls(row["supplier_id"], row["name"], row["phone"],
                   row["email"], row["address"])

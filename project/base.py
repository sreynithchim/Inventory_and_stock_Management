"""Abstract parent class. Every saved object (Product, Supplier, Transaction)
inherits from BaseEntity."""
from abc import ABC, abstractmethod


class BaseEntity(ABC):
    def __init__(self, entity_id):
        self._id = entity_id          # protected attribute

    @property
    def id(self):
        return self._id

    @abstractmethod
    def to_row(self):
        """Return a dictionary that will be written as one CSV row."""
        pass

    @abstractmethod
    def get_info(self):
        """Return a text that describes the object."""
        pass

"""Custom exceptions used by the Inventory and Stock Management System."""


class InventoryError(Exception):
    """Parent class of all errors in this project."""
    pass


class NotFoundError(InventoryError):
    """Raised when a product or supplier ID does not exist."""
    pass


class InsufficientStockError(InventoryError):
    """Raised when we try to sell more than the stock we have."""
    pass


class InvalidInputError(InventoryError):
    """Raised when a value (price, quantity, ...) is not valid."""
    pass

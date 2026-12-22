# Project Report: Inventory and Stock Management System

## 1. Problem
Small shops often track stock on paper. This causes wrong quantities, forgotten re-orders and no record of who supplied or bought what.

## 2. Objectives
- Add, update, delete and search products.
- Manage product quantities.
- Record purchases (stock goes up) and sales (stock goes down).
- Manage supplier information.
- Generate stock reports.
- Save every record in CSV files so data is not lost when the program closes.
- Demonstrate the 10 required OOP concepts.

## 3. System Design
The program has 3 layers:
1. **Menu layer** (`main.py`): asks the user for input, prints results, catches errors.
2. **Logic layer** (`inventory.py`): the `Inventory` class applies the rules (e.g. cannot sell more than we have).
3. **Data layer** (`file_handler.py`): reads and writes CSV files.

The classes (see `docs/UML.md`): `BaseEntity` (abstract) -> `Product` -> `PerishableProduct`; `BaseEntity` -> `Supplier`; `BaseEntity` -> `Transaction` (abstract) -> `Purchase`, `Sale`; plus `Inventory` and `FileHandler`.

### CSV files
| File | Columns |
|---|---|
| `products.csv` | product_id, name, category, price, quantity, min_stock, supplier_id, expiry_date |
| `suppliers.csv` | supplier_id, name, phone, email, address |
| `purchases.csv` | transaction_id, product_id, quantity, unit_price, total, date, party (= supplier ID) |
| `sales.csv` | transaction_id, product_id, quantity, unit_price, total, date, party (= customer) |
| `stock_report.csv` | product_id, name, category, quantity, price, stock_value, status |

Flow: program starts -> `load_all()` reads the CSVs into objects -> every change (add, sell, buy...) calls `save_all()` -> CSVs are always up to date.

## 4. OOP Concepts: where and how

| # | Concept | Where in the code | Explanation |
|---|---|---|---|
| 1 | Class and Object | `Product`, `Supplier`, `Purchase`, `Sale`, `Inventory` | A class is a blueprint; we create many objects, e.g. 6 `Product` objects in `seed_data.py`. |
| 2 | Constructor | `__init__` in every class | Sets the starting values: `Product("P001", "USB", "Electronics", 6.5, 40, "S003", 10)`. |
| 3 | Encapsulation | `_price`, `_quantity`, `_name` + `@property` | Data is hidden (underscore). The setter checks it: `price = -5` raises `InvalidInputError`, so bad data can never enter an object. |
| 4 | Inheritance | `PerishableProduct(Product)`, `Purchase(Transaction)`, `Sale(Transaction)` | Child classes reuse the parent's code with `super().__init__()` and add or change only what is different (e.g. `expiry_date`). |
| 5 | Polymorphism | `get_info()`, `get_status()` | Same method name, different behaviour. `PerishableProduct.get_status()` returns `EXPIRED` for old milk, while `Product.get_status()` only returns OK/LOW. `Purchase.get_info()` and `Sale.get_info()` print differently. |
| 6 | Abstraction | `BaseEntity` and `Transaction` (use `ABC`, `@abstractmethod`) | They define *what* a child must have (`to_row`, `get_info`, `get_type`) but not *how*. You cannot create `BaseEntity()` directly. |
| 7 | Composition | `Inventory` has lists of `Product`, `Supplier`, `Purchase`, `Sale` and a `FileHandler` | "Has-a" relationship. `Inventory` is built from other objects and uses them to do its job. |
| 8 | Methods | Instance: `add_stock()`, `remove_stock()`. Class: `Product.from_row(row)`. Static: `Product.is_valid_price(price)` | Instance methods use `self` (one object's data). Class methods use `cls` and are good for creating objects. Static methods use neither - just a helper function inside the class. |
| 9 | Exception Handling | `exceptions.py`, `main.py`, `file_handler.py` | Custom errors (`NotFoundError`, `InsufficientStockError`, `InvalidInputError`). `try/except` stops the program from crashing, `finally` always runs (e.g. closes the file). |
| 10 | File Handling | `FileHandler` (uses the `csv` module) | `DictReader` reads rows into dictionaries, `DictWriter` writes them back. Objects convert themselves with `to_row()` and `from_row()`. |

## 5. How each feature works
- **Add product**: checks the supplier exists -> creates a `Product` (or `PerishableProduct` if an expiry date is given) with an auto ID (`P001`, `P002`...) -> saves to `products.csv`.
- **Update / delete product**: finds by ID; update keeps the old value when you press Enter; unknown ID raises `NotFoundError`.
- **Manage quantity**: set the exact quantity after a stock count (the setter rejects negatives).
- **Record purchase**: `add_stock()` -> new `Purchase` object -> saved in `purchases.csv`.
- **Record sale**: `remove_stock()` first. If stock is too low, `InsufficientStockError` is raised and **nothing is saved**. Otherwise a `Sale` is saved in `sales.csv`.
- **Suppliers**: add, update, delete, list. A supplier used by a product cannot be deleted.
- **Stock report**: for each product, quantity x price = stock value, plus status (OK / LOW / OUT OF STOCK / EXPIRED), saved to `stock_report.csv`.

## 6. Results (sample run)
```
ID    Name                    Qty     Price       Value  Status
P001  USB Flash Drive 32GB     45      6.50      292.50  OK
P002  Wireless Mouse           20      9.00      180.00  OK
P003  Notebook A5             170      1.20      204.00  OK
P004  Ballpoint Pen (blue)      4      0.30        1.20  LOW
P005  Fresh Milk 1L            20      1.80       36.00  OK
P006  Instant Noodles         200      0.40       80.00  OK
Total stock value: $793.70
```
Tested cases: selling more than stock -> error message; unknown ID -> error; negative price -> error; deleting a supplier in use -> error; data stays in the CSV after restarting.

## 7. Conclusion
The system manages a full stock cycle (supplier -> purchase -> stock -> sale -> report), keeps all data in CSV, and shows all 10 required OOP concepts. Possible future work: login, graphs, a GUI, barcode scanning.

# Inventory and Stock Management System (Python OOP)

Console application to manage products, stock quantities, suppliers, purchases and sales.
All data is stored in CSV files inside the `data/` folder.

## Requirements
- Python 3.10 or newer (uses `match/case`). No extra packages needed.

## Installation
```bash
git clone https://github.com/Engpiseth369/inventory-stock-management.git
cd inventory-stock-management
python seed_data.py     # optional: creates sample data
python main.py          # start the program
```

## Project structure
| File | Purpose |
|---|---|
| `main.py` | Menu and user input |
| `inventory.py` | `Inventory` class - all business logic |
| `product.py` | `Product`, `PerishableProduct` |
| `supplier.py` | `Supplier` |
| `transaction.py` | `Transaction`, `Purchase`, `Sale` |
| `base.py` | Abstract class `BaseEntity` |
| `file_handler.py` | Read/write CSV |
| `exceptions.py` | Custom exceptions |
| `seed_data.py` | Creates sample data |
| `data/*.csv` | `products`, `suppliers`, `purchases`, `sales`, `stock_report` |
| `docs/UML.md` | Class diagram |

## Usage example
```
Choose: 7            (Record purchase)
Product ID: P004
Quantity bought: 100
Buying price per unit: 0.20
Saved: PU003 | PURCHASE | P004 x100 @ $0.20 = $20.00 | from supplier S001 | ...

Choose: 8            (Record sale)
Product ID: P001
Quantity sold: 2
Customer name: Dara
Saved: SA004 | SALE | P001 x2 @ $6.50 = $13.00 | customer Dara | ...

Choose: 10           (Stock report -> also saved to data/stock_report.csv)
```

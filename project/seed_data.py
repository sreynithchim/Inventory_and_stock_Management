from inventory import Inventory

inv = Inventory("data")
if len(inv.get_products()) > 0:
    print("Data already exists - nothing to do.")
else:
    inv.add_supplier("Angkor Trading Co.", "012 345 678", "sales@angkortrading.com", "Phnom Penh")
    inv.add_supplier("Mekong Fresh Foods", "098 765 432", "info@mekongfresh.com", "Siem Reap")
    inv.add_supplier("TechSource Cambodia", "077 111 222", "hello@techsource.com", "Phnom Penh")

    inv.add_product("USB Flash Drive 32GB", "Electronics", 6.50, 40, "S003", 10)
    inv.add_product("Wireless Mouse", "Electronics", 9.00, 25, "S003", 8)
    inv.add_product("Notebook A5", "Stationery", 1.20, 120, "S001", 20)
    inv.add_product("Ballpoint Pen (blue)", "Stationery", 0.30, 4, "S001", 30)
    inv.add_product("Fresh Milk 1L", "Food", 1.80, 30, "S002", 10, "2027-01-15")
    inv.add_product("Instant Noodles", "Food", 0.40, 200, "S002", 50, "2027-06-30")

    inv.record_purchase("P001", 20, 5.50)
    inv.record_purchase("P003", 50, 0.90)
    inv.record_sale("P001", 15, "Dara")
    inv.record_sale("P002", 5, "Sokha")
    inv.record_sale("P005", 10, "")
    inv.generate_stock_report()
    print("Sample data created in data/")

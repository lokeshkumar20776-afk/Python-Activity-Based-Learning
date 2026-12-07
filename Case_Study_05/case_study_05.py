# Warehouse Inventory Reconciliation
products = [
    ("Keyboard", 100, 40, 70, 68, 90),
    ("Mouse", 150, 30, 80, 100, 120),
    ("Monitor", 50, 20, 25, 45, 60)
]
print("WAREHOUSE STOCK RECONCILIATION")
for name, opening, received, dispatched, physical, target in products:
    expected = opening + received - dispatched
    discrepancy = physical - expected
    replenishment = max(target - physical, 0)
    status = "MATCH" if discrepancy == 0 else "MISMATCH"
    print("\nProduct:", name)
    print("Expected Closing:", expected)
    print("Physical Closing:", physical)
    print("Discrepancy:", discrepancy, "|", status)
    print("Replenishment Required:", replenishment)

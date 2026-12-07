# Retail Billing with Multiple Discount Rules
products = [
    ("Headphones", "electronics", 2200, 1),
    ("Shirt", "clothing", 1200, 2),
    ("Rice Bag", "grocery", 900, 1)
]
tax_rates = {"electronics": 0.18, "clothing": 0.12, "grocery": 0.05}
subtotal = 0
for name, category, price, quantity in products:
    subtotal += price * quantity
discount = min(subtotal * 0.10, 1000) if subtotal >= 5000 else 0
discount_ratio = discount / subtotal if subtotal > 0 else 0
tax_total = 0
print("ITEMIZED RETAIL INVOICE")
for name, category, price, quantity in products:
    line = price * quantity
    discounted_line = line * (1 - discount_ratio)
    tax = discounted_line * tax_rates[category]
    tax_total += tax
    print(name, "| Qty:", quantity, "| Amount:", round(line, 2),
          "| Tax:", round(tax, 2))
total = subtotal - discount + tax_total
print("Subtotal: Rs.", round(subtotal, 2))
print("Discount: Rs.", round(discount, 2))
print("Tax: Rs.", round(tax_total, 2))
print("Amount Payable: Rs.", round(total, 2))

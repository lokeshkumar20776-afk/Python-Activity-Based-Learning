# 3. Retail Billing with Multiple Discount Rules
## Problem Statement
Process multiple products, quantities, category-specific taxes, threshold discounts and maximum concession limits to generate an invoice.
## Objectives
- Calculate line subtotals and taxes.
- Apply threshold discount with a maximum cap.
- Generate an itemized invoice.
## Assumptions
- Electronics tax 18%, groceries 5%, clothing 12%.
- Discount is 10% when pre-tax subtotal is at least Rs. 5000.
- Discount is capped at Rs. 1000 and applied before tax.
## Algorithm
1. Read product records.
2. Calculate subtotal.
3. Determine discount and cap it.
4. Apply discount proportionally to line values.
5. Calculate category taxes.
6. Display invoice and amount payable.
## Pseudocode
```text
START
READ product list
CALCULATE subtotal
IF subtotal >= 5000: discount = MIN(10% of subtotal, 1000)
ELSE discount = 0
APPLY discount proportionally
CALCULATE category-wise tax
DISPLAY invoice
STOP
```
## Test Cases
- Subtotal Rs. 3000: no discount.
- Subtotal Rs. 5000: discount Rs. 500.
- Subtotal Rs. 15000: discount capped at Rs. 1000.
## Conclusion
The program produces an itemized bill using category tax rates and capped threshold discounts.

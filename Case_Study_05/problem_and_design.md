# 5. Warehouse Inventory Reconciliation
## Problem Statement
Compare opening stock, incoming quantities, dispatched quantities and physical closing stock; detect discrepancies and calculate replenishment.
## Objectives
- Calculate expected closing stock.
- Compare expected and physical stock.
- Calculate replenishment to target stock.
## Assumptions
- Expected closing = opening + received - dispatched.
- Discrepancy = physical closing - expected closing.
- Replenishment = max(target - physical closing, 0).
## Algorithm
1. Read product stock records.
2. Calculate expected closing stock.
3. Compare expected and physical stock.
4. Calculate discrepancy.
5. Calculate replenishment quantity.
6. Display reconciliation report.
## Pseudocode
```text
START
FOR each product
  expected = opening + received - dispatched
  discrepancy = physical - expected
  replenishment = MAX(target - physical, 0)
  DISPLAY status and values
STOP
```
## Test Cases
- Keyboard expected 70, physical 68: mismatch -2; replenish 22 to target 90.
- Mouse expected 100, physical 100: match.
- Physical stock above target: replenishment 0.
## Conclusion
The program identifies stock differences and calculates the quantity needed to meet target inventory.

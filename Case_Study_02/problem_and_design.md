# 2. Employee Payroll and Deduction Analysis
## Problem Statement
Calculate gross salary from basic pay, allowances, overtime and incentives; apply progressive deductions and print a salary statement.
## Objectives
- Calculate allowances, overtime and gross salary.
- Apply progressive deductions.
- Display net salary in a formatted statement.
## Assumptions
- HRA = 20% and travel allowance = 10% of basic pay.
- Overtime = 1.5 times hourly basic rate; 26 working days and 8 hours per day.
- Deduction: 5% on first Rs. 20000, 10% on next Rs. 20000, 15% above Rs. 40000.
## Algorithm
1. Read employee details.
2. Calculate HRA and travel allowance.
3. Calculate hourly rate and overtime pay.
4. Calculate gross salary.
5. Apply progressive deduction slabs.
6. Calculate and print net salary.
## Pseudocode
```text
START
READ name, basic, overtime hours, incentive
CALCULATE HRA, travel allowance and overtime pay
gross = basic + allowances + overtime + incentive
CALCULATE progressive deduction on gross
net = gross - deduction
DISPLAY salary statement
STOP
```
## Test Cases
- Basic Rs. 30000, 10 overtime hours, incentive Rs. 2500: Gross about Rs. 43663.46.
- Zero overtime hours: overtime pay is zero.
- Gross salary Rs. 18000: deduction is Rs. 900.
## Conclusion
The program calculates employee earnings and applies progressive deductions to obtain net pay.

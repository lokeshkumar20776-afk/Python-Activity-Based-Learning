# Employee Payroll and Deduction Analysis
name = "Ravi"
basic = 30000
overtime_hours = 10
incentive = 2500
hra = basic * 0.20
travel = basic * 0.10
hourly_rate = basic / (26 * 8)
overtime_pay = hourly_rate * 1.5 * overtime_hours
gross = basic + hra + travel + overtime_pay + incentive
if gross <= 20000:
    deduction = gross * 0.05
elif gross <= 40000:
    deduction = 20000 * 0.05 + (gross - 20000) * 0.10
else:
    deduction = 20000 * 0.05 + 20000 * 0.10 + (gross - 40000) * 0.15
net = gross - deduction
print("EMPLOYEE SALARY STATEMENT")
print("Employee:", name)
print("Basic Pay: Rs.", round(basic, 2))
print("HRA: Rs.", round(hra, 2))
print("Travel Allowance: Rs.", round(travel, 2))
print("Overtime Pay: Rs.", round(overtime_pay, 2))
print("Incentive: Rs.", round(incentive, 2))
print("Gross Salary: Rs.", round(gross, 2))
print("Total Deduction: Rs.", round(deduction, 2))
print("Net Salary: Rs.", round(net, 2))

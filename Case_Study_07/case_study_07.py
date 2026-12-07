# Tuple-Based Employee Shift Conflict Detection
shifts = [
    ("Ravi", "Monday", 9, 13),
    ("Ravi", "Monday", 12, 16),
    ("Sita", "Monday", 10, 14),
    ("Ravi", "Tuesday", 9, 12),
    ("Sita", "Monday", 14, 17)
]
conflict_found = False
print("EMPLOYEE SHIFT CONFLICT REPORT")
for i in range(len(shifts)):
    for j in range(i + 1, len(shifts)):
        emp1, day1, start1, end1 = shifts[i]
        emp2, day2, start2, end2 = shifts[j]
        if emp1 == emp2 and day1 == day2:
            if start1 < end2 and start2 < end1:
                print(emp1, "has overlapping shifts on", day1,
                      ":", start1, "-", end1, "and", start2, "-", end2)
                conflict_found = True
if not conflict_found:
    print("No shift conflicts found")

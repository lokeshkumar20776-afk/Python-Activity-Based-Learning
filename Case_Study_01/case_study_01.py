# University Scholarship Allocation
applicants = [
    ("Asha", 88, [82, 79, 91], 92, 180000),
    ("Bharat", 84, [72, 68, 80], 88, 210000),
    ("Charan", 91, [59, 95, 90], 95, 150000),
    ("Divya", 88, [85, 81, 86], 94, 170000),
    ("Eshan", 79, [70, 76, 80], 72, 120000)
]
eligible = []
print("SCHOLARSHIP ELIGIBILITY")
for name, aggregate, subjects, attendance, income in applicants:
    reasons = []
    if aggregate < 75: reasons.append("aggregate below 75")
    if min(subjects) < 60: reasons.append("a subject below 60")
    if attendance < 75: reasons.append("attendance below 75")
    if income > 250000: reasons.append("income above limit")
    if not reasons:
        eligible.append((name, aggregate, attendance, income))
        print(name, ": ELIGIBLE")
    else:
        print(name, ": NOT ELIGIBLE -", ", ".join(reasons))
eligible.sort(key=lambda item: (-item[1], -item[2], item[3]))
print("\nFINAL RANKING")
for rank, student in enumerate(eligible, start=1):
    print(rank, student[0], "Aggregate:", student[1],
          "Attendance:", student[2], "Income:", student[3])

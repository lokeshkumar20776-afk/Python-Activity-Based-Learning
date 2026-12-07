# University Academic Progression Audit
students = [
    ("Anil", [55, 62, 48], 82, True),
    ("Bhavana", [65, 35, 72], 88, True),
    ("Chandu", [45, 50, 42], 68, True),
    ("Deepthi", [70, 66, 80], 90, False)
]
print("ACADEMIC PROGRESSION AUDIT")
for name, marks, attendance, prerequisites_complete in students:
    issues = []
    for subject_index in range(len(marks)):
        if marks[subject_index] < 40:
            issues.append("Subject " + str(subject_index + 1) + " failed")
    if attendance < 75:
        issues.append("Attendance below 75%")
    if not prerequisites_complete:
        issues.append("Prerequisite not completed")
    if len(issues) == 0:
        print(name, ": ELIGIBLE FOR PROGRESSION")
    else:
        print(name, ": NOT ELIGIBLE -", "; ".join(issues))

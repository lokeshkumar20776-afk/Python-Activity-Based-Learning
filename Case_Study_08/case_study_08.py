# Multi-Stage Scholarship Shortlisting
candidates = [
    ("Asha", 91, 90, 180000),
    ("Bharat", 85, 88, 220000),
    ("Charan", 89, 82, 250000),
    ("Divya", 85, 95, 190000),
    ("Eshan", 78, 76, 150000),
    ("Farah", 72, 85, 280000)
]
quota = 3
qualified = []
for candidate in candidates:
    name, marks, attendance, income = candidate
    if marks >= 70 and attendance >= 80 and income <= 300000:
        qualified.append(candidate)
qualified.sort(key=lambda item: (-item[1], -item[2], item[3]))
selected = qualified[:quota]
waitlisted = qualified[quota:]
print("SELECTED SCHOLARSHIP CANDIDATES")
for rank, candidate in enumerate(selected, start=1):
    print(rank, candidate[0], "Marks:", candidate[1],
          "Attendance:", candidate[2], "Income:", candidate[3])
print("\nWAITLISTED DUE TO QUOTA")
for candidate in waitlisted:
    print(candidate[0])

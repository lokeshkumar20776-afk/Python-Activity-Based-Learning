# Multi-Criteria Internship Candidate Ranking
candidates = [
    ("Meena", 88, 82, 90),
    ("Nikhil", 84, 90, 85),
    ("Oviya", 92, 58, 95),
    ("Pranav", 78, 80, 80),
    ("Ritu", 65, 70, 75)
]
qualified = []
for name, academic, assessment, attendance in candidates:
    if academic >= 65 and assessment >= 60 and attendance >= 75:
        score = 0.50 * academic + 0.40 * assessment + 0.10 * attendance
        qualified.append((name, academic, assessment, attendance, score))
qualified.sort(key=lambda item: (-item[4], -item[2], -item[3]))
print("INTERNSHIP CANDIDATE RANKING")
for rank, item in enumerate(qualified, start=1):
    print(rank, item[0], "Weighted Score:", round(item[4], 2),
          "Assessment:", item[2], "Attendance:", item[3])

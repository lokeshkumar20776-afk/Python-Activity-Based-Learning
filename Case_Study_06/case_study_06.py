# Student Marks Matrix Analysis
students = ["Anu", "Balu", "Charan", "Deepa"]
subjects = ["Python", "Maths", "English"]
marks = [[85, 78, 90], [65, 55, 60], [45, 40, 50], [92, 88, 95]]
totals = []
print("STUDENT-WISE ANALYSIS")
for i in range(len(marks)):
    total = sum(marks[i])
    average = total / len(subjects)
    totals.append(total)
    print(students[i], "Total:", total, "Average:", round(average, 2))
print("\nSUBJECT-WISE AVERAGES")
for j in range(len(subjects)):
    column_total = 0
    for i in range(len(marks)):
        column_total += marks[i][j]
    average = column_total / len(marks)
    print(subjects[j], "Average:", round(average, 2))
    if average < 50:
        print("Warning: Low class average in", subjects[j])
top_index = totals.index(max(totals))
print("\nTop Performer:", students[top_index], "Total:", totals[top_index])

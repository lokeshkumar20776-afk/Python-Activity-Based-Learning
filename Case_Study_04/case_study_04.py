# Attendance Recovery Computation
attended = 42
conducted = 60
threshold = 0.75
if conducted <= 0 or attended < 0 or attended > conducted:
    print("Invalid attendance data")
else:
    current = attended / conducted * 100
    print("Current Attendance:", round(current, 2), "%")
    all_attended = 0
    while (attended + all_attended) / (conducted + all_attended) < threshold:
        all_attended += 1
    future_80 = 0
    while (attended + 0.80 * future_80) / (conducted + future_80) < threshold:
        future_80 += 1
    print("Minimum classes if all are attended:", all_attended)
    print("Minimum future classes at 80% attendance:", future_80)

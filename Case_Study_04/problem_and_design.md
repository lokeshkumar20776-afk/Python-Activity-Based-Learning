# 4. Attendance Recovery Computation
## Problem Statement
Calculate current attendance and determine future classes required to reach an eligibility threshold under different future attendance scenarios.
## Objectives
- Calculate current attendance percentage.
- Find minimum additional classes if all are attended.
- Compare an 80% future attendance scenario.
## Assumptions
- Attendance = attended / conducted * 100.
- Eligibility threshold is 75%.
- Future scenario B assumes 80% attendance in upcoming classes.
## Algorithm
1. Read attended and conducted classes.
2. Validate that conducted is positive and attended is within range.
3. Calculate current percentage.
4. Use a loop to find minimum future classes for 100% attendance.
5. Repeat for the 80% scenario.
6. Display results.
## Pseudocode
```text
START
READ attended, conducted
VALIDATE input
current = attended / conducted * 100
future = 0
WHILE projected attendance < 75%: increase future
future80 = 0
WHILE projected attendance with 80% future attendance < 75%: increase future80
DISPLAY values
STOP
```
## Test Cases
- 42/60: current 70%; 12 classes at 100% attendance are required.
- 48/60: already eligible; zero classes required.
- 61 attended out of 60: invalid.
## Conclusion
The program uses iteration to calculate the minimum future classes needed for eligibility.

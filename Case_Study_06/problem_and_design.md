# 6. Student Marks Matrix Analysis
## Problem Statement
Analyse a student marks matrix, calculate row-wise and column-wise statistics, identify the top performer and detect low-average subjects.
## Objectives
- Store marks in a nested list.
- Calculate student totals and averages.
- Calculate subject averages and identify the top performer.
## Assumptions
- Rows represent students; columns represent subjects.
- Marks are out of 100.
- A subject is flagged if its class average is below 50.
## Algorithm
1. Store names, subjects and marks matrix.
2. Calculate each student's total and average.
3. Calculate each subject's average using column traversal.
4. Find the highest student total.
5. Flag subjects with average below 50.
6. Display analysis.
## Pseudocode
```text
START
FOR each student row: calculate total and average
FOR each subject column: calculate average
IF subject average < 50: flag subject
FIND student with maximum total
DISPLAY summaries
STOP
```
## Test Cases
- Deepa scores 92, 88, 95: top performer.
- Subject average below 50: subject is flagged.
- One-student matrix: average equals that student's row mean.
## Conclusion
The program uses nested lists and loops to analyse student and subject performance.

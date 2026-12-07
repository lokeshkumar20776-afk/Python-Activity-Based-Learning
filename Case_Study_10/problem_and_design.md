# 10. University Academic Progression Audit
## Problem Statement
Combine semester marks, subject pass conditions, attendance and prerequisite completion to determine progression eligibility and identify outstanding requirements.
## Objectives
- Evaluate subject-wise pass status and attendance.
- Check prerequisite completion.
- Determine progression eligibility and report unmet conditions.
## Assumptions
- Each subject is passed with marks >= 40.
- Attendance must be >= 75%.
- All prerequisites must be completed.
- Progression requires every condition to pass.
## Algorithm
1. Read student marks, attendance and prerequisite status.
2. Check each subject against pass mark.
3. Check attendance.
4. Check prerequisite completion.
5. Collect all unmet conditions.
6. Display progression decision and reasons.
## Pseudocode
```text
START
FOR each student
  SET issues = empty list
  FOR each subject mark: IF mark < 40 add subject failure
  IF attendance < 75 add attendance issue
  IF prerequisite incomplete add prerequisite issue
  IF issues empty: ELIGIBLE
  ELSE: NOT ELIGIBLE
  DISPLAY status and issues
STOP
```
## Test Cases
- All marks >=40, attendance 82, prerequisites complete: eligible.
- One subject mark 35: not eligible.
- Prerequisite incomplete: not eligible.
## Conclusion
The program audits academic conditions and explains why a student can or cannot progress.

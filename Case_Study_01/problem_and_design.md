# 1. University Scholarship Allocation
## Problem Statement
Evaluate applicants using aggregate marks, subject-wise minimum scores, attendance and income criteria; rank eligible students and resolve ties.
## Objectives
- Validate academic, attendance and income details.
- Identify applicants meeting every eligibility condition.
- Rank by aggregate descending, attendance descending, then income ascending.
## Assumptions
- Marks and attendance are percentages from 0 to 100.
- Eligibility: aggregate >= 75, every subject >= 60, attendance >= 75%, annual family income <= Rs. 250000.
- Ties: higher attendance, then lower income; exact ties retain input order.
## Algorithm
1. Read applicant records.
2. Validate numeric ranges.
3. Check all eligibility conditions.
4. Store eligible applicants.
5. Sort using the stated tie-break rules.
6. Display decisions and ranking.
## Pseudocode
```text
START
READ applicant records
FOR each applicant
  CHECK aggregate, subject marks, attendance and income
  IF all conditions pass: ADD to eligible list
  ELSE: record rejection reasons
SORT eligible by aggregate DESC, attendance DESC, income ASC
DISPLAY decisions and ranking
STOP
```
## Test Cases
- Aggregate 88, all subjects >=60, attendance 92, income 180000: Eligible.
- One subject mark 59: Not eligible.
- Attendance 72: Not eligible.
## Conclusion
The program checks multiple eligibility rules and ranks qualified applicants using deterministic tie-break criteria.

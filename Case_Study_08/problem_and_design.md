# 8. Multi-Stage Scholarship Shortlisting
## Problem Statement
Apply minimum academic eligibility, attendance requirements, income conditions and ranking rules to select candidates within a fixed scholarship quota.
## Objectives
- Apply all shortlisting conditions.
- Rank qualified candidates.
- Select candidates up to the quota.
## Assumptions
- Eligibility: marks >= 70, attendance >= 80%, income <= Rs. 300000.
- Quota is 3.
- Ranking: marks descending, attendance descending, income ascending.
## Algorithm
1. Read candidates and quota.
2. Check marks, attendance and income.
3. Store qualified candidates.
4. Sort by ranking criteria.
5. Select the first quota candidates.
6. Display selected and waitlisted candidates.
## Pseudocode
```text
START
READ candidate records and quota
FOR each candidate
  IF all eligibility rules pass: ADD to qualified
SORT qualified by marks DESC, attendance DESC, income ASC
SELECT first quota candidates
DISPLAY selected and waitlisted lists
STOP
```
## Test Cases
- Candidate with 91 marks, 90 attendance and income Rs. 180000 qualifies.
- Attendance 76%: not qualified.
- Four qualified candidates and quota 3: top three selected, one waitlisted.
## Conclusion
The program shortlists candidates against eligibility rules and a fixed quota.

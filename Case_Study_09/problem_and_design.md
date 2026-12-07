# 9. Multi-Criteria Internship Candidate Ranking
## Problem Statement
Evaluate candidate marks, assessment scores and attendance; rank qualified candidates and apply deterministic tie-breaking rules.
## Objectives
- Validate all minimum requirements.
- Calculate a weighted score.
- Rank candidates with tie-break rules.
## Assumptions
- Eligibility: academic marks >= 65, assessment >= 60, attendance >= 75%.
- Weighted score = 50% academic + 40% assessment + 10% attendance.
- Ties use higher assessment, then higher attendance.
## Algorithm
1. Read candidate details.
2. Check minimum eligibility.
3. Calculate weighted score for eligible candidates.
4. Sort by weighted score, assessment and attendance descending.
5. Display ranks.
## Pseudocode
```text
START
READ candidates
FOR each candidate
  CHECK academic, assessment and attendance minimums
  IF eligible: calculate weighted score and store
SORT by weighted score DESC, assessment DESC, attendance DESC
DISPLAY ranked candidates
STOP
```
## Test Cases
- Academic 88, assessment 82, attendance 90: eligible; score 85.8.
- Assessment 58: not eligible.
- Equal weighted score: higher assessment ranks first.
## Conclusion
The program applies multi-criteria eligibility and a weighted ranking formula.

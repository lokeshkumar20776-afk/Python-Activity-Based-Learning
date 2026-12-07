# 7. Tuple-Based Employee Shift Conflict Detection
## Problem Statement
Represent employee shifts as tuples, compare time intervals, detect overlaps and identify employees with conflicting schedules.
## Objectives
- Store shift data in tuples.
- Compare shifts assigned to the same employee.
- Report overlapping intervals.
## Assumptions
- A shift is (employee, day, start_hour, end_hour).
- Time uses 24-hour decimal hours.
- Shifts overlap when start1 < end2 and start2 < end1 on the same employee and day.
## Algorithm
1. Store shift tuples.
2. Compare every pair using nested loops.
3. Check employee and day.
4. Apply the interval-overlap condition.
5. Display conflicting pairs or a no-conflict message.
## Pseudocode
```text
START
READ shifts
FOR i from 0 to length-1
  FOR j from i+1 to length-1
    UNPACK both tuples
    IF same employee and day and intervals overlap
      DISPLAY conflict
IF no conflict: DISPLAY no conflicts
STOP
```
## Test Cases
- Ravi Monday 9-13 and 12-16: conflict.
- Sita Monday 10-14 and 14-17: no overlap.
- Same employee on different days: no conflict.
## Conclusion
The program detects overlapping employee shifts using tuple unpacking and interval comparisons.

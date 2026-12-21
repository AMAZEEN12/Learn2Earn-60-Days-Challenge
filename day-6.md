# Checkpoint
## Algorithm to total study minutes from three days.
Step 1: Collect the input - study_minutes from today, study_minutes from yesterday, study_minutes from two days ago.

Step 2: Ignore negative inputs

Step 3: Ignore texts/strings

Step 4: IF input is an empty list, total is 0

Step 5: Start total at 0

Step 6: Add valid study_minutes and display result

### Examples:
1. Given [15, -25, 30]: Total study_minutes should equal 45.

2. Given [ ]: Total study_minutes should equal 0.

3. Given [20, 40, 40]: Total study_minutes should equal 100.

### Short Explanation:
This design does not allow for negative inputs and strings so in the event that a person mistakenly inputs a negative number or a string, it ignores it and only adds valid study_minutes. It also starts the summation from 0 so that calculation of normal values is done correctly.

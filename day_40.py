def count_durations(durations):
    count = 0
    for minutes in durations:
        if minutes >= 0: 
            count += 1
    return count

def total_minutes(sessions):
    total = 0
    for minutes in sessions:
        total += minutes
    return total
print(total_minutes([20, 30]))

#Bug report: total_minutes
#Expected: total_minutes([20, 30]) returns 50.

#Before: The call was total_minutes(50) and it failed with: TypeError: 'int' object is not iterable

#Causes:
#1. I passed the expected answer (50) instead of the list of sessions.
#2. 'return' was inside the loop, so it would stop after the first item.
#3. 'total = minutes' replaced the total instead of adding to it.

#Fixes:
#1. Called total_minutes([20, 30])
#2. Moved 'return' out of the loop
#3. Changed '=' to '+='

#After: The program prints 50.
#How I verified it: I ran day_40.py and checked the output against 20 + 30
#AI help: AI suggested the causes and steps without rewriting my code. I made the changes and ran it myself.
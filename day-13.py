minutes = int(input("How long have you been reading (in minutes and numbers only)?"))
target = 90
if minutes == 0:
    print("Not Started")
elif minutes >= target:
    print("Completed")
else:
    print("In Progress")
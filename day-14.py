minutes = int(input("How long did you spend studying (in minutes and numbers only)?"))
topic = input("What topic did you study today?").strip()
target = 90
if minutes == 0:
    print("Not Started")
elif minutes >= target and topic == "":
    print("Please input a topic.")
elif minutes >= target:
    print("Completed")
else:
    print("In Progress")
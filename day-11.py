name = input("What is your name?\n")
time = input("How long did you study for?(in minutes)\n")
cleaned_name = name.strip()
report = f'{name} studied for {time} minutes.'
print(report)
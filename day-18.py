sessions = []
while True:
    print("1. Add a new study duration\n2. List all entries\n3. Sum all entries\n4. Exit\n")
    user_input = input("Choose an option\n").strip()
    if user_input == "1":
        study_duration = int(input("How much time have you spent studying?"))
        sessions.append(study_duration)
    elif user_input == "2":
        print(sessions)    
    elif user_input == "3":
        print(sum(sessions))
    elif user_input == "4":
        break
    else:
        print("Invalid option.")        
        
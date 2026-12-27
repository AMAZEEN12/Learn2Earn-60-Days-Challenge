sessions = []

def calculating_sessions():
    while True:
        print("1. Add new study session\n2. List all valid entries\n3. Add all valid entries\n4. Check longest session\n5. Exit")
        user_input = input("Choose an option\n")
        if user_input == "1":
            session_input = int(input("List at most 3 valid sessions."))
            if len(sessions) >= 3:
                print("Cannot take more than 3 valid sessions.")
            else:
                if session_input <= 0:
                    print("Session cannot be negative or 0.")
                else:
                    sessions.append(session_input)
        elif user_input == "2":
            print(sessions)
        elif user_input == "3":
            print(sum(sessions))
        elif user_input == "4":
            print(max(sessions))
        elif user_input == "5":
            break
        else:
            print("Invalid option")
calculating_sessions()

def analyse_sessions(sessions):
    valid_sessions = []
    for minutes in sessions:
        if isinstance(minutes, int) and minutes > 0 and len(valid_sessions) < 3:
            valid_sessions.append(minutes)
    print(sum(valid_sessions))
    print(valid_sessions)
    print(max(valid_sessions, default = 0))
analyse_sessions([20, -30, 50, "abc", 45])
analyse_sessions([20, -30, 0])
analyse_sessions([20, 30, 50])
analyse_sessions([20, 50, 45, 100])
analyse_sessions([])

#Only whole numbers above 0 count. Other entries are skipped.
#Only the first 3 valid sessions are kept.
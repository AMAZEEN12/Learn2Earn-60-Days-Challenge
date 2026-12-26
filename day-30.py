learners = [
    {
        'id': 'L001',
        'name': input("What is your name?"),
        'study_sessions': [-20, 30, -50]
    },
    {
        'id': 'L002',
        'name': input("What is your name?"),
        'study_sessions': [70, 90, 33]
    },       
    {
        'id': 'L003',
        'name': input("What is your name?"),
        'study_sessions': [90, 32, 59]
    }
    ]

def learner_records(learner):
    total = 0
    for minutes in learner.get('study_sessions'):
        if minutes < 0:
            raise ValueError
        else:
            total += minutes
    return total

for learner in learners:
    
    cleaned_name = learner.get('name').strip()
    if cleaned_name == '':
        print("Please enter a name")
        continue
    try:
        total_study = learner_records(learner)
        print(f'{cleaned_name} spent {total_study} minutes reading.')
    except ValueError:
        print(f"{cleaned_name} can't have negative minutes.")

        
   
#The list has 3 dictionaries in it and I loop through them to get the total for each of them.
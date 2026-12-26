learners = [
    {
        'id': 'L001',
        'name': 'Gift',
        'study_sessions': [20, 30, 50]
    },

    {
        'id': 'L002',
        'name': 'Japheth',
        'study_sessions': [70, 90, 33]
    },
       
    {
        'id': 'L003',
        'name': 'Grace',
        'study_sessions': [90, 32, 59]
    }
    ]

def learner_records(learner):
    total = (sum(learner.get('study_sessions')))
    return total


for learner in learners:
    total_study = learner_records(learner)
    print(f'{learner.get('name')} spent {total_study} minutes reading.')
   
#The list has 3 dictionaries in it and I loop through them to get the total for each of them.
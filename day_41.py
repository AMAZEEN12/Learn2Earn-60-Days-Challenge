from day_33 import add_learner

for test_id in ["", " ", "L001", "l001", " L001 "]:
    learners = {}
    add_learner(learners, "L001", "Ada", 10)
    try:
        add_learner(learners, test_id, "Chidi", 10)
        print(repr(test_id), "Accept")
    except ValueError:
        print(repr(test_id), "Reject")
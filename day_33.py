def add_learner(learners, learner_id, name, target):
    if target <= 0:
        raise ValueError("Target not accepted")
    if  name.strip() == "":
        raise ValueError("Name cannot be empty")
    if learner_id in learners:
        raise ValueError("ID is already taken. Learner ID cannot be duplicated.")
    learners[learner_id] = {
        'name': name,
        'target': target
    }
import pytest
from day_33 import add_learner

def test_target_zero():
    learners = {}
    with pytest.raises(ValueError):
        add_learner(learners, "L001", "Blessing", 0)

def test_name():
    learners = {}
    with pytest.raises(ValueError):
        add_learner(learners, "L001", "", 10)

def test_learner_id():
    learners = {}
    add_learner(learners, "L001", "Ada", 20)
    with pytest.raises(ValueError):
       add_learner(learners, "L001", "Chidi", 20)

def test_valid_name():
    learners = {}
    add_learner(learners, "L003", "Blessing", 10)
    assert learners["L003"]["name"] == "Blessing"

# For day 34, I had to fix a validation test in the name test so that when a valid name is inputted, it
# passes. Previously written tests still pass the validations and testing.
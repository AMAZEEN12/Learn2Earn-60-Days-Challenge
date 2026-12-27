import pytest
from day_40 import count_durations

def test_zero_is_counting():
    assert count_durations([0, 10]) == 2
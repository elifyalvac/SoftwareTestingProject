import random

# Flaky codes
# def test_flaky_example():
#    assert random.choice([True, False])


def test_flaky_example():
    result = random.choice([True, False])
    assert isinstance(result, bool)
import random

# Flaky codes
# def test_flaky_example():
#     assert random.choice([True, False])


# def test_flaky_example():
#     result = random.choice([True, False])
#     assert isinstance(result, bool)


def test_flaky_example(monkeypatch):
    monkeypatch.setattr(random, "choice", lambda options: True)
    result = random.choice([True, False])
    assert result is True
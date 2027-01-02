#!/usr/bin/python3
def get_average(numbers):
    """Calculate and return the average of a list."""
    count = len(numbers)
    if count == 0:
        return 0
    total = 0
    for n in numbers:
        total += n
    return total / count


if __name__ == "__main__":
    scores = [10, 20, 30]
    assert get_average(scores) == 20.0
    print("Valid average:", get_average(scores))
    empty_scores = []
    assert get_average(empty_scores) == 0
    print("Empty average:", get_average(empty_scores))

#!/usr/bin/python3
def get_average(numbers):
    """Calculate and return the average of a list."""
    total = 0
    count = len(numbers)
    for n in numbers:
        total += n
    average = total / count
    return average


if __name__ == "__main__":
    scores = [10, 20, 30]
    print("Valid average:", get_average(scores))
    empty_scores = []
    print("Empty average:", get_average(empty_scores))

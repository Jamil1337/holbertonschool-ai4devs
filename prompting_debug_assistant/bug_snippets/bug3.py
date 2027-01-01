#!/usr/bin/python3
def get_average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)


data = []
avg = get_average(data)
print("Average:", avg)

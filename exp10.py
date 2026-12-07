def positive_sum(numbers):
    total = 0
    for number in numbers:
        if number > 0:
            total += number
    return total


def negative_sum(numbers):
    total = 0
    for number in numbers:
        if number < 0:
            total += number
    return total


count = int(input("Enter number of integers: "))
numbers = []

for i in range(count):
    number = int(input(f"Enter integer {i + 1}: "))
    numbers.append(number)

print("Positive sum:", positive_sum(numbers))
print("Negative sum:", negative_sum(numbers))
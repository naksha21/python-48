def factorial(number):
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result


number = int(input("Enter a positive number: "))

if number < 0:
    print("Please enter a positive number.")
else:
    print("Factorial:", factorial(number))
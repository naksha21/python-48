def check_number(number):
    if number > 0:
        return "Positive"
    if number < 0:
        return "Negative"
    return "Zero"


number = int(input("Enter an integer: "))
print(check_number(number))
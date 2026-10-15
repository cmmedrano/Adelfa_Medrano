sum = 0
difference = 0

number1 = float(input("Enter first number: "))
number2 = float(input("Enter second number: "))

def calculate_sum():
    global sum
    sum = number1 + number2

    print("The sum is: ", sum)

def calculate_difference():
    global difference
    difference = number1 - number2
    print("The difference is: ", difference)

calculate_sum()
calculate_difference()

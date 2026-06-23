from tracemalloc import stop


name = "priya"
age = 20
print("My name is", name, "and I am", age, "years old.")

# 1. Classify a person's age : child, teenager, adult, senior
# if age < 13:
#     print("You are a child.")
# elif age < 20:
#     print("You are a teenager.")
# elif age < 65:
#     print("You are an adult.")
# else:
#     print("You are a senior.")

# 2. Movie ticket pricing
# if age >= 18:
#     ticket_price = 12
# else:
#     ticket_price = 8

# # Apply discount on Wednesday
# is_wednesday = False  # Set this to True if it's Wednesday
# if is_wednesday:
#     ticket_price -= 2

# print("Your movie ticket costs $", ticket_price)

# 3. recommend a type of pet food based on the pet's species and age.(e.g., dog< 2 years - puppy food , cat : >5 years - senior cat food)

# pet =input("Enter your pet's species (dog/cat): ").lower()
# age = int(input("Enter your pet's age in years: "))

# if pet == "dog":
#     if age < 2:
#         print("You should feed your dog puppy food.")
#     elif age < 7:
#         print("You should feed your dog adult dog food.")
#     else:
#         print("You should feed your dog senior dog food.")
# elif pet == "cat":
#     if age > 5:
#         print("You should feed your cat senior cat food.")
#     else:
#         print("You should feed your cat adult cat food.")

# 4.check if a password is weak , medium , hard criteria < 6 chars (weak), 6-10 chars (medium), > 10 chars (hard)
# password = input("Enter your password: ")
# if len(password) < 6:
#     print("Your password is weak.")
# elif len(password) <= 10:   
#     print("Your password is medium.")
# else:
#     print("Your password is hard.")

# 5.take a number(1-12) as input and print the corresponding month name if the number is invalid print "Invalid month number"

# month_number = int(input("Enter a month number (1-12): "))
# if month_number == 1:
#     print("January")
# elif month_number == 2:
#     print("February")
# elif month_number == 3:
#     print("March")
# elif month_number == 4:
#     print("April")
# elif month_number == 5:
#     print("May")
# elif month_number == 6:
#     print("June")
# elif month_number == 7:
#     print("July")
# elif month_number == 8:
#     print("August")
# elif month_number == 9:
#     print("September")
# elif month_number == 10:
#     print("October")
# elif month_number == 11:
#     print("November")
# elif month_number == 12:
#     print("December")
# else:
#     print("Invalid month number")

# 6. take a number and operator (+,-,*,/) use switch case to perform the operation and print the result. If the operator is invalid, print "Invalid operator".
# number1 = float(input("Enter the first number: "))
# number2 = float(input("Enter the second number: "))
# operator = input("Enter an operator (+, -, *, /): ")

# if operator == "+":
#     result = number1 + number2
#     print("Result:", result)
# elif operator == "-":
#     result = number1 - number2
#     print("Result:", result)
# elif operator == "*":
#     result = number1 * number2
#     print("Result:", result)
# elif operator == "/":
#     if number2 != 0:
#         result = number1 / number2
#         print("Result:", result)
#     else:
#         print("Error: Division by zero is not allowed.")
# else:
#     print("Invalid operator.")

# 7.take a color input(red yellow green) and print:
# red - stop
# yellow - get ready
# green - go

# color = input("Enter a color (red, yellow, green): ").lower()

# if color == "red":
#     print("stop")
# elif color == "yellow":
#     print("get ready")
# elif color == "green":
#     print("go")
# else:
#     print("Invalid color")

# 8.sum of digits of a number
# number = int(input("Enter a number: "))
# sum_of_digits = 0
# while number > 0:
#     digit = number % 10
#     sum_of_digits += digit
#     number //= 10
# print("Sum of digits:", sum_of_digits)

# 9.Reverse a number
# number = int(input("Enter a number: "))
# reverse = 0
# while number > 0:
#     digit = number % 10
#     reverse = reverse * 10 + digit
#     number //= 10
# print("Reverse of the number:", reverse)

# 10.palindrome number
# number = int(input("Enter a number: "))
# original_number = number
# reverse = 0
# while number > 0:
#     digit = number % 10
#     reverse = reverse * 10 + digit
#     number //= 10
# if original_number == reverse:
#     print(original_number, "is a palindrome number.")

# 11 count the number of digits in a number
# number = int(input("Enter a number: "))
# count = 0
# while number > 0:
#     number //= 10
#     count += 1
# print("Number of digits:", count)

# 12.multiplication table of a number
# number = int(input("Enter a number: "))
# print("Multiplication table of", number)
# for i in range(1, 11):
#     print(number, "x", i, "=", number * i)



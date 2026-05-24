

# Simple if statement
age = 18

if age >= 18:
    print("You are eligible to vote")


# if-else statement
num = 10

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# if-elif-else statement
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


# Taking input from user
age = int(input("Enter your age: "))

if age >= 18:
    print("Adult")
else:
    print("Minor")


# Positive, Negative or Zero
num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# Largest of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("A is greater")
else:
    print("B is greater")


# Largest of three numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print("A is largest")
elif b > a and b > c:
    print("B is largest")
else:
    print("C is largest")


# Check divisible by 5
num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")


# Check leap year
year = int(input("Enter year: "))

if year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


# Nested if
age = int(input("Enter your age: "))

if age >= 18:
    if age >= 60:
        print("Senior Citizen")
    else:
        print("Adult")
else:
    print("Minor")


# Login system example
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "1234":
        print("Login Successful")
    else:
        print("Wrong Password")
else:
    print("Wrong Username")


# Check vowel or consonant
ch = input("Enter a character: ")

if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")


# Short hand if
num = 10

if num > 5: print("Greater than 5")


# Short hand if-else
a = 20
b = 10

print("A is greater") if a > b else print("B is greater")


# Logical operators with conditions
age = 25
citizen = True

if age >= 18 and citizen:
    print("Eligible to vote")


# Using OR operator
day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Weekday")


# Using NOT operator
is_raining = False

if not is_raining:
    print("You can go outside")


# Check pass or fail
marks = int(input("Enter marks: "))

if marks >= 35:
    print("Pass")
else:
    print("Fail")


# Electricity bill example
units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 5
else:
    bill = units * 10

print("Electricity Bill:", bill)


# ATM withdrawal example
balance = 5000
withdraw = int(input("Enter amount to withdraw: "))

if withdraw <= balance:
    print("Withdrawal Successful")
else:
    print("Insufficient Balance")


# Temperature checking
temp = int(input("Enter temperature: "))

if temp > 30:
    print("Hot Weather")
elif temp > 20:
    print("Normal Weather")
else:
    print("Cold Weather")
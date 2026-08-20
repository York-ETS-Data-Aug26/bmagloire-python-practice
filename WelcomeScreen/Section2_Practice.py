'''
Section 2
-Ask for a number and print whether it is positive, negative, or zero.
-Ask for a number and print whether it is even or odd.
-Given three numbers, print the largest one.
-Ask for a test score (0–100) and print the letter grade: A for 90+, B for 80+, C for 70+, D for 60+, otherwise F.
-Ask for a year and print whether it is a leap year.
-Ask the user for a password. Print "Access granted" only if it matches a stored value, otherwise "Access denied".
-Given a person's age, print the ticket price: free under 5, $8 for 5–17, $15 for 18–64, $10 for 65+.
-Ask for a single character and print whether it is a vowel, a consonant, or not a letter at all.
'''


'''
#Problem 1
number = int(input("Enter a number: "))

if number > 0:
    print("This is ofcourse a positive number")
elif number == 0:
    print("This is ofcourse a zero")
else:
    print("This is ofcourse a negative number")
'''

'''
#Problem 2
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("This is an even number")

else:
    print("This is an odd number")

'''
'''
#Problem 3

number1 = int(input("Enter a number: "))
number2 = int(input("Enter a number: "))
number3 = int(input("Enter a number: "))

myList = [number1, number2, number3]
print("The largest number is", max(myList))
'''
'''
#Problem 4
testScore = int(input("Enter a number (0-100): "))

if testScore >= 90:
    print("A")
elif testScore >= 80:
    print("B")
elif testScore >= 70:
    print("C")
elif testScore >= 60:
    print("D")
elif testScore >= 0:
    print("F")
'''
'''
#Problem 5
year = int(input("Enter a year: "))

if year % 4 == 0:
    print("It is a leap year")
else:
    print("It is not a leap year")

'''

'''
#Problem 6
passwordGuess = input("Whats the password: ")
password = "Chicken"

if passwordGuess == password:
    print("Access granted")
else:
    print("Access denied")

'''

'''

#Problem 7

age = int(input("Enter a number: "))
if age < 5:
    print("free under 5")
elif age >= 5 and age < 17:
    print("$8 for ages 5-17")
elif age >= 18 and age < 65:
    print("$15 for ages 18-64")
elif age >= 65:
    print("$10 for ages 65+")
'''

'''
#Problem 8

character = input("Enter a character: ")
if character == "a" or character == "e" or character == "i" or character == "o" or character == "u":
    print("This is a vowel.")
elif character.isalpha():
    print("This is a consonant.")
else:
    print("This is not a letter at all.")

'''







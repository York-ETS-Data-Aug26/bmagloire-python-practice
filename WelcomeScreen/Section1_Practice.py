'''

-#Store your name in a variable and print Hello, <name>!
-#Store two numbers in variables and print their sum, difference, product, and quotient.
-Given a rectangle's width and height as variables, print its area and perimeter.
-Convert a temperature of 25 degrees Celsius to Fahrenheit and print the result.
-Ask the user to enter a number, then print that number doubled.
-Ask the user for two numbers and print their average.
-Given a price of 19.99 and a tax rate of 8%, print the total cost rounded to 2 decimal places.
-Store a sentence in a variable. Print it in all uppercase, then all lowercase, then print how many characters it contains.
-Ask the user for their first and last name separately, then print their full name as one string.
-Given a number of total minutes (e.g. 135), print how many whole hours and leftover minutes that is.


'''
'''
#Problem 1
name = "Brandon"
print("Hello,", name)

'''
'''
#Problem 2
x = 5
y = 10
print( x + y)
print( x - y)
print( x * y)
print( x / y)
'''
'''
#Problem 3
width = int(input("Enter the width of the rectangle: "))
height = int(input("Enter the height of the rectangle: "))
print("The area of the rectangle: ", width * height)
print("The perimeter of the rectangle: ", width * width + height * height)
'''
'''
#Problem 4
celsius = float(input("Enter the temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(fahrenheit)
'''
'''
#Problem 5
number = int(input("Enter the number: "))
doubled_number = number * 2
print(doubled_number)
'''
'''
#Problem 6
first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))
average = (first_number + second_number) / 2
print(average)
'''
'''
#Problem 7
price = 19.99
taxRate = .08
#Gives me the
tax = price * taxRate
total = price + tax
print(round(total, 2))
'''
'''
#Problem 8
sentence = "I love taking showers."
print(sentence.upper(), sentence.lower(), len(sentence))
'''
'''
#Problem 9
firstName = input("Enter your first name: ")
lastName = input("Enter your last name: ")
print(firstName + " " + lastName)
'''
'''
#Problem 10
totalMins = int(input("Enter total minutes: "))

hours = totalMins // 60
minutes = totalMins % 60

print(hours, "hours, ", minutes, "minutes")
'''

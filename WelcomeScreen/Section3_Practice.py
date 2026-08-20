
'''
Section 3
-Print the numbers 1 through 20, one per line.
-Print the numbers from 10 down to 1, then print "Liftoff!"
-Print the 7 times table from 7×1 up to 7×12.
-Sum all the numbers from 1 to 100 and print the total.
-Ask the user for a number n and print the sum of all even numbers from 1 to n.
-Print the multiplication table for 1–9 as a formatted grid.
-Print numbers 1–100, but print "Fizz" instead for multiples of 3, "Buzz" instead for multiples of 5, and "FizzBuzz" instead for multiples of both.
-Count how many vowels are in a string the user enters.
Compute the factorial of a number using a loop.
Keep asking the user for a number until they enter one between 1 and 10, then print it.
Write a number-guessing game: pick a secret number, and keep prompting until the user guesses it, printing "too high" or "too low" each time.
Ask the user for numbers repeatedly until they type "done", then print the count, sum, and average of what they entered.
'''
from itertools import count

'''
#Problem 1

for x in range(1,21):
    print(x)
'''
'''
#Problem 2
for x in range(10, 0, -1):
    print(x)
print("Liftoff!")
'''
''''
#Problem 3
for x in range(7, 91, 7):
    print(x)
'''
'''
#Problem 4
total = 0
for x in range(101):

    total += x
print(total)

'''

'''
#Problem 5
total = 0
n = int(input("Enter a number: "))

for x in range(0, n, 2):
    total += x
print(total)
'''
'''

#Problem 6

for x in range(1,9):
    for y in range(1,9):
        print(x * y, end="\t")

    print()
'''
'''
#Problem 7
#Print numbers 1–100, but print "Fizz" instead for multiples of 3, "Buzz" instead for multiples of 5, and "FizzBuzz" instead for multiples of both.
# chcekc if number if divisible by 3 and 5 first and then check them individually.
for x in range(1,101):
    if x % 3 == 0 and x % 5 == 0:
        print("FizzBuzz")
    elif x % 3 == 0:
        print("Fizz")
    elif x % 5 == 0:
        print("Buzz")
    else:
        print(x)
'''
'''
#Problem 8
totalvowels = 0
sentence = input("Enter a sentence: ")
for char in sentence:
    if char == "a" or char == "e" or char == "i" or char == "o" or char == "u":
        totalvowels = totalvowels + 1
print(totalvowels)
'''
#Problem 9(27) - Compute the factorial of a number using a loop.
# number = 4
# factorial = 1
# for x in range(1, number + 1):
#     factorial *= x
#
# print(factorial)

#Problem 28
# userNumber = int(input("Enter a number: "))
#
# if userNumber > 1 and userNumber < 10:
#     print(userNumber)
# elif not(1 < userNumber < 10):
#     print("Please enter a number between 1 and 10.")

#Problem 29

# secretNumber = 36
#
# while(True):
#     guess = int(input("Pick a number(Ill tell you if its higher or lower): "))
#
#     if guess > secretNumber:
#         print("Too high.")
#
#     elif guess < secretNumber:
#         print("Too low.")
#
#     elif guess == secretNumber:
#         print("Ding Ding Ding Correct! You win.... nothing...")
#         break
#     else:
#         print("Please enter valid interger.")

#Problem 30
# list = []
#     if(entries == "done")
#         theSum = sum(list)
#         theLen = len(list)
#         average = sum / len
#         print(average)
#         break
# while(True):
#     entries = int(input("Enter a couple numbers and let me know when your done by typing 'done': "))
#     if entries == int:
#         list.append(entries)
#     elif(entries == "done"):
#         theSum = sum(list)
#         theLen = len(list)
#         average = sum / len
#         print(average)
#         break

# numbersList = []
# while True:
#     user_input = input("Enter a number(or type 'done'): ")
#     if user_input == "done":
#         theSum = sum(numbersList)
#         theLen = len(numbersList)
#         average = sum / len
#         print(f"The Average: {average}")
#
#         else:
#             print("No numbers entered.")



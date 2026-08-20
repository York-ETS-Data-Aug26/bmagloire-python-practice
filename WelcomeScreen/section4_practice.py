# Problem 31
# def greet(name):
#     print("Hello, " + name + "!")
#
# greet("Brandon")
# greet("David")
# greet("Frank")


#Problem 32
# def is_even(number):
#     if number % 2 == 0:
#         return True
#
#     return False
# print(is_even(11))

#Problem 33
# def largestNum(num1,num2,num3):
#     if num1 >= num2 and num1 >= num3:
#         return "num1 is the largest number"
#     elif num2 >= num3 and num2 >= num1:
#         return "num2 is the largest number"
#     else:
#         return "num3 is the largest number"
#
#
# largest = largestNum(10,10,2)
# print(largest)

#Problem 34
def celsius_to_fahrenheit(c):
    f = (c * 9 / 5) + 32

    for i in range(0,110,10):
        print(f"The conversion is {c} degrees Celsius to {f}")

celsius_to_fahrenheit(0)
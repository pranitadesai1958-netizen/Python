#Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

from functools import reduce

user_input = input("Enter the numbers in list: ")

Data = []
for i in user_input.split():
    Data.append(int(i))


CheckMax = lambda No1, No2: No1 if No1 > No2 else No2


RData = reduce(CheckMax, Data)
print("Maximum number is:", RData)
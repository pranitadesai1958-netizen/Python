#write a program which accepts one number and prints all odd numbers till that number.

num = int(input("enter the number:"))

value = 0

for i in range(1,num+1,2):
    print(i)

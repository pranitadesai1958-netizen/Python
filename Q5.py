#Write a program which accepts one number and checks whether it is divisible by 3 and 5.

num = int(input("enter the number:"))

if(num % 3==0) and (num%5==0):
    print("number is divisible by 3 and 5")

else:
    print("number not divisible by 3 and 5")
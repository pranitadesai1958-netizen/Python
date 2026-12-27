#Write a program which accepts one number and checks whether it is prime or not.

num = int(input("enter the number:"))


if num<=1:
    print("number is not prime")

else:
   primeno = True
   for i in range(2, num):
       if num%i == 0:
         primeno = False

if primeno:
   print("its a prime number")

else:
   print("it's not a prime number")

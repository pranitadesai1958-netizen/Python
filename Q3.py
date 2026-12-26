#Write a program which accepts one number and prints factorial of that number.

no = int(input("enter the number:"))

fact = 1


for i in range(1, no +1):
    fact = fact *i

print(fact)
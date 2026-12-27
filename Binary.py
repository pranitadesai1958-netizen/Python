#write a program which accepts one number and prints binary equivalent

num = int(input("Enter a number: "))


binary = bin(num)[2:]

print(f"Binary equivalent: {binary}")


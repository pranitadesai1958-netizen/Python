#write a program which accepts one number and prints sum of first N natural numbers.
no = int(input("enter the number:"))
sum = 0

for i in range(1, no+1):
    sum = sum + i
     

print(sum)


# write a program which accepts one number and checks whether its a palindrome or not.

num = int(input("Enter a number: "))


if str(num) == str(num)[::-1]:  # reverses the number(Str   )
    print("Yes, it is a palindrome.")
else:
    print("No, it is not a palindrome.")
#Write a function to display: Data type, Memory address and Size in bytes of a variable entered by user.

from sys import getsizeof

No =int(input("Enter the number:"))

print(type(No))
print(id(No))
print(getsizeof(No))

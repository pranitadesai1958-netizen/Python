# Write a lambda function usinvg  reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

ChkProd = lambda num : reduce(lambda a,b: a*b, num)

def main():
    n = input("Enter the list of numbers:")

    Data = []

    for i in n.split():
        Data.append(int(i))

    print("Product of all elements:",ChkProd(Data))

if __name__ =="__main__":
    main()


# Write a lambda function usinvg  filter() which accepts a list of numbers and returns the count of even numbers.

retCount = lambda no : no%2==0

def main():
    num = input("enter the list of numbers:")

    Data = []

    for i in num.split():
        Data.append(int(i))

    FData = list(filter(retCount,Data))

    print("list of even numbers is:", FData)

if __name__ =="__main__":
    main()
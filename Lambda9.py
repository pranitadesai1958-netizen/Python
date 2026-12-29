#write a lambda function which accepts two numbers and returns multiplication.

ChkMulti = lambda No1, No2: No1 * No2

def main():
    No1 = int(input("Enter number one:"))

    No2 = int(input("Enter number two:"))

    Ans = ChkMulti(No1, No2)

    print("Multiplication is:", Ans)

if __name__ == "__main__":
    main()
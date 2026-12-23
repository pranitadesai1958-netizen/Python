# user defined function is: A function used to perform specific task ceated by user unlike inbuilt function taken from system.

def multiplication(no1, no2):
    Result = 0
    Result = no1 * no2
    return Result

def main():
    Value1 = int(input("enter first number:"))
    Value2= int(input("enter second number:"))

    Ans = multiplication(Value1, Value2)
    print("multiplication is:", Ans)
    


if __name__ == "__main__":
    main()
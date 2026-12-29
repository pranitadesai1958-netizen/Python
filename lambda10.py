#Write a lambda funcction which accepts three numbers and returns largest number.

def ChkLarge(num1,num2, num3):
    if(num1 > num2 and num1 > num3):
        return num1

    elif(num2 > num1 and num2>num3):
        return num2

    else:
        return num3
    

def main():
    no1 = int(input("enter 1st number:"))
    no2 = int(input("enter 2nd number:"))
    no3 = int(input("enter 3rd number:"))

    Ans = ChkLarge(no1,no2,no3)

    print("Largest number is:", Ans)

if __name__ == "__main__":
    main()

#Write a lambda function which accepts two numbers and returns addition.

Add = lambda no1, no2 : no1+no2



def main():
    no1 = int(input("Enter 1st number:"))

    no2 = int(input("Enter 2nd number:"))

    Ans = Add(no1, no2)


    print("Addition is:", Ans
          )

if __name__ =="__main__":
    main()

    


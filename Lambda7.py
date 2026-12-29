# Write a lambda function which accepts one number and returns true if divisible by 5.

checknum = lambda no : no%5==0  

def main():
    no = int(input("enter the number:"))


    print("The value is:",checknum(no))

if __name__ =="__main__":
    main()
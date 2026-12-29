#write a lambda function which accepts one number and returns true if number is even otherwise False.

checkeven = lambda no : True if no%2==0 else False

def main():
    no = int(input("enter the number:"))


    print("The value is:",checkeven(no))

if __name__ =="__main__":
    main()






#Write a lambda function which accepts one number and returns True if number is odd or false


checkodd = lambda no : True if no%2==1 else False

def main():
    no = int(input("enter the number:"))


    print("The value is:",checkodd(no))

if __name__ =="__main__":
    main()
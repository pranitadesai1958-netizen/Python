#Write a lambda function which accepts one number and returns square of that number.

square = lambda no : no**2



def main():

    no = int(input("Enter the number:"))

    print("Square of the number is:", square(no))

if __name__ =="__main__":
    main()
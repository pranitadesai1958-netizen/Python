#Write a function which accepts one number and returns cube of the number.

Checkcube = lambda no : no**3



def main():

    no = int(input("Enter the number:"))

    print("Square of the number is:", Checkcube(no))

if __name__ =="__main__":
    main()
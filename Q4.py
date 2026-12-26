#Write a program which accepts one number and prints cube of that number.

def cube(x):
    result = x * x * x

    print("Cube of the number is:", result)

def main():
    no = int(input("enter the number:"))

    result = cube(no)

if __name__ == "__main__":
    main()


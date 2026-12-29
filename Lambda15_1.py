#Write a lambda function using map()which accepts a list of numbers and returns a list of square of each number.

Square = lambda No : No**2

def main():
    
    user_input = input("enter the numbers is list:")
    Data =[]

    for i in user_input.split():
        Data.append(int(i))


    print("Input Data:",Data)
    MData = list(map(Square,Data))

    print("List of numbers with their squares are:", MData)


if __name__ == "__main__":
    main()
    
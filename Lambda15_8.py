#Write a lambda function using filter()which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

ChckDiv = lambda No: No%3==0 and No%5==0

def main():
    user_input = input("Enter the list of numbers:")

    Data = []

    for i in user_input.split():
        Data.append(int(i))

    FData = list(filter(ChckDiv,Data))

    print("List divisible by 3 and 5 are:", FData)

if __name__ =="__main__":
    main()
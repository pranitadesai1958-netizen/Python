#Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

CheckOdd = lambda No : No%2== 1

def main():
    user_input = input("enter the numbers is list:")
    Data =[]
    for i in user_input.split():
            Data.append(int(i))

    
    FData = list(filter(CheckOdd,Data))
    print("List of even numbers are:", FData)
    
    
if __name__ == "__main__":
    main()
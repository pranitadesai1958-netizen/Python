#Write a lambda function using filter() which accepts a list of numbers and returns the list of even numbers.

CheckEven = lambda No : No%2== 0

def main():
    user_input = input("enter the numbers is list:")
    Data =[]
    for i in user_input.split():
            Data.append(int(i))

    
    FData = list(filter(CheckEven,Data))
    print("List of even numbers are:", FData)
    
    
if __name__ == "__main__":
    main()
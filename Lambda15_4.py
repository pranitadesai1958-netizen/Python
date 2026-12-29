#Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.
from functools import reduce

Addition = lambda No1 , No2 : No1 + No2

def main():
    user_input = input("enter the numbers is list:")
    Data =[]
    for i in user_input.split():
            Data.append(int(i))

    
    RData = reduce(Addition,Data)
    print("Addition is:", RData)
    
    
if __name__ == "__main__":
    main()
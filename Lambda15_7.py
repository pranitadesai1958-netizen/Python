#Write a lambda function using filter()which accepts a list of strings and return a list of strings having length greater than 5.


CheckStr = lambda A : len(A) > 5

def main():
    Char = input("enter the list of strings:")
    Data =[]
    for i in Char.split():
            Data.append(str(i))

    
    FData = list(filter(CheckStr,Data))
    print("List of strings having greater length is:", FData)
    
    
if __name__ == "__main__":
    main()
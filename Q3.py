#write a program which accepts one number and prints sum of digits

def Add(no):
    result = 0

    for num in str(no):
        result+= int(num)
        

    return result


def main():
    num = int(input("enter the number:"))
    total = Add(num)

    print("addition of digits is:", total)



if __name__ == "__main__":
    main()
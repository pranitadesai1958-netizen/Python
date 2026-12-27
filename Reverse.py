#write a program which accepts one number and prints reverse of that number.

def reverse(num):
    revnum = str(num)[::-1]
    return int(revnum)

def main():
    Data = int(input("Enter the number: "))
    print("Reversed Data is: ", reverse(Data))

if __name__ == "__main__":
    main()
#Write a program which contains one function ChkGreater() that accepts two nos and print the greater no,

def ChkGreater(a,b):
    if a > b:
     return a
    else:
     return b



def main():
    num1 = int(input("enter 1st number:"))
    num2 = int(input("enter 2nd number:"))

    result = ChkGreater(num1, num2)

    print("The greater number is: ", result)

if __name__ =="__main__":
   main()
    
    


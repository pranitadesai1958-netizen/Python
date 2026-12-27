#write a program which accepts the number and check whether its a perfect number or not.

def Perfect(num):
    Sum = 0
    for i in range(1,(num//2)+1):
        if(num%i==0):
            Sum =Sum +i
    return Sum
            

def main():

    no = int(input("Enter the number:"))

    if no> 0 and Perfect(no) == no:
        print("Its a perfect number")
    else:
        print("Its not a perfect number")

if __name__ =="__main__":
    main()




    
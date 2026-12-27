#Write a program that accepts one number and prints its factors

def fact(num):
    for i in range(1, num + 1):
        if num % i == 0:
            print(i)
          

    


def main():
    no = int(input("enter the number:"))

    ret= fact(no)

    return ret

    
    

if __name__ =="__main__":
    main()
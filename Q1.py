#write a program which accepts one number and prints multiplication table of that number.

def multi(num):
    for x in range(1,11):

     print(num, "*", x ,"=", num * x)   

def main():
   result = multi(4)

  

   

if __name__ =="__main__":
   main()
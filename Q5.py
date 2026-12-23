# DIfference between: print() and return
# print() function returns the value or message to the user while running on console, while
# rerturn send the value back to the function used. Its reusable.

def Addition(A, B):
    return A+ B #--> returns the addition in result(variable)
   


def main():
    result = Addition(10,11)

    print("Addition is:", result)  #--> prints the value after addition

if __name__ =="__main__":
    main()



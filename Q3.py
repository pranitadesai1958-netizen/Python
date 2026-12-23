# explain the reason: # we defined a function with no parameters in which we considered a variable x and 
# gave the value 10 which was then displayed on console by print function. However we mentioned fun() so that it gets called, however mentioned print(x) 
# once the program is run gives error as there is no context of print outside the function

def fun():   
    x = 10
    print(x)

fun()
print(x)

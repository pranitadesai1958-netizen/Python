# Write a function that doesn't return anything just print a message. 
#Explain the default return value of such function.

def display():
    print("Inside display:", display)

display()


# The console return the default value where display is stored as we haven't provide any other value or message to print inside display function. Its a none/void function.

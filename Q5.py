#write a program which accepts marks and displays grade
#condition example: >= 75= Distinction, >= 60 =first class, >=50 -> Second class, <50 ->Fail

Marks = float(input("enter marks:"))

if (Marks>= 75):
    print("Student gets Distinction")
elif(Marks>=60):
    print("Student gets First class")
elif(Marks>=50):
    print("Student gets Second Class")
else:
    print("Student gets Fail")
# Python program: Find the oldest among 3 ages

age1 = int(input("Enter the first age  : "))
age2 = int(input("Enter the second age : "))
age3 = int(input("Enter the third age : "))

if age1 > age2 and age1 > age3 :
    print(age1," is older age ")
elif age2 > age1 and age2 > age3 :
    print(age2," is older age")
else :
    print(age3," is older age ")
    
# Write a program that take a user input of three angles and will find out whether it can form a triangle or not.

angle1 = int(input("Enter the input for 1st angle : "))
angle2 = int(input("Enter the input for 2nd angle : "))
angle3 = int(input("Enter the input for 3rd angle : "))

sum = angle1 + angle2 + angle3

if(sum == 180) :
    print("The given angles can form a triangle")
else :
    print("The given angle cannot form a triangle")
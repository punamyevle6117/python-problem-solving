# Write a program that will take user input of cost price and selling price and determines whether its a loss or a profit

c = int(input("Enter the cost price : "))
s = int(input("Enter the selling price : "))

if (c > s) :
    print("You're in Loss")
elif (s > c) :
    print("You're in Profit")
else :
    print("No Profit, No Loss")
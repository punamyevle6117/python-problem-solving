# Write a program to find the simple interest when the value of principle,rate of interest and time period is given.

# SI = (P * R * T ) / 100

p = int(input("Enter the value of principle : "))
r = int(input("Enter the rate of intrest : "))
t = int(input("Enter the time period : "))

SI = (p * r * t ) / 100

print("Simple Intrest : ", SI)

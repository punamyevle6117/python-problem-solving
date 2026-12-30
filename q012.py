# Write a program to find the volume of the cylinder. Also find the cost when ,when the cost of 1litre milk is 40Rs.

# Volume = 3.14 * (r ** 2) * h
# Liters = Volume / 1000
# Cost = Litres * 40
PI = 3.14 

r = int(input("Enter the radius of cylinder : "))
h = int(input("Enter the height of cylinder : "))

Volume = PI * (r ** 2) * h

print("Volume of the cylinder : ")

litre = Volume / 1000

print(litre,"L milk present in cylinder ")

cost = litre * 40

print(f"Total cost of {litre} litre milk is {cost:.2f}")


# Write a program to find the euclidean distance between two coordinates.

# d = \|(x2 - x1)^2 + (y2 - y1)^2

import math

x1 = int(input("Enter value for x1 coordinate : "))
y1 = int(input("Enter value for y1 coordinate : "))
x2 = int(input("Enter value for x2 coordinate : "))
y2 = int(input("Enter value for y2 coordinate : "))

d = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print("Euclidean distance between two points are : ",d)
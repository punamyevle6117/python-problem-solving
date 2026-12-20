# Write a program that will reverse a four digit number.Also it checks whether the reverse is true.

num = int(input("Enter the four digit number : "))
original = num
reverseNum = 0
while num > 0 :
    digit = num % 10
    reverseNum = (reverseNum * 10 )+ digit
    num = num // 10

print("Original Number : ",original)
print("Reverse Number : ",reverseNum)

if original == reverseNum :
    print("Reverse is equal to origin")
else :
    print("Reverse is not equal to origin ")
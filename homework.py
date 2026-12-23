# Nested if

num = int(input("Enter a number: "))

if num > 0:
    if num % 2 == 0:
        print("Positive Even Number")
    else:
        print("Positive Odd Number")

elif num == 0:
    print("Number is Zero")

else:
    print("Negative Number")
# Nested for

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

#star pattern

for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

#bitwise operator

a = 5
b = 3

print("Bitwise AND:", a & b)

#OR

a = 5
b = 3

print("Bitwise OR:", a | b)

#XOR

a = 5
b = 3

print("Bitwise XOR:", a ^ b)

#NOT

a = 5
print("Bitwise NOT:", ~a)


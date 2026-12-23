# While Loop
i = 0
while i <= 100:
    print(i)
    i = i + 1


# Elif Statement
day = 3
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
else:
    print("Invalid day")


# If-Else Statement
a = 5
b = 10
if a > b:
    print("A is greater than B")
else:
    print("B is greater than A")

#nested if

age = 16
mark = 85

if age >= 18:
    print("Eligible")

    if mark >= 35:
        print("Pass")
    else:
        print("Fail")

else:
    print("Not Eligible")

#for loop
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

for fruit in fruits:
    print(fruit)

#range function(single)
for i in range(1, 11):
    print(i)


#start and stop
for i in range(1, 11):
    print(i)
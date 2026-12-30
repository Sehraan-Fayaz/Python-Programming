# Factorial of a number
a = int(input("Enter the number: "))
total = 1
for i in range(1,a+1):
    total *= i
print(f"The factorial of {a} is {total}")
a = int(input("Enter the number: "))

def pattern(n):
    if n==1:
     return "*"
    print("*" * n)
    return pattern(n-1)
f1= pattern(a)
print(f1)

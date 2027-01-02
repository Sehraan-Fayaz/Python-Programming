a = int(input("Enter the natural number: "))

def sum(n):
    if n == 1:
        return 1
    return n*sum(n-1)
f = sum(a)
print(f)

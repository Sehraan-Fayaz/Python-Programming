a1 = int(input("Enter number 1: "))
b1 = int(input("Enter number 2: "))
c1 = int(input("Enter number 3: "))

def greatest(a,b,c):
    if(a>b and a>c):
        print("Greatest number is ", a)
    elif(b>a and b>c):
        print("Greatest number is ", b)
    else:
        print("Greatest number is ", c)

greatest(a1,b1,c1)
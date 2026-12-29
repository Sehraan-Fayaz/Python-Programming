a = int(input("Enter marks for subject 1: "))
b = int(input("Enter marks for subject 2: "))
c = int(input("Enter marks for subject c: "))


if(a<33 or b<33 or c<33):
    print("Failed in one subject thus failed")
elif(((a+b+c)/300)*100 >= 40/100):
    print("Passed")
f = ((a+b+c)/300)*100
print("Obtained Percentage: ",f)
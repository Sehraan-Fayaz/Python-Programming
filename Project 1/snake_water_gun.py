import random

a = random.choice(["snake", "water", "gun"])

l = ["snake", "water", "gun"]
b = input("Enter your Choice:  \n").strip().lower()
print(f"You choose {b.capitalize()} Computer choose {a.capitalize()}")
if(b not in l):
    print("Your choice was Invalid ")
else:
    if(a == "snake" and b == "water"):
        print("You Lost :(")
    elif(a == "water" and b == "gun"):
        print("You Lost :(")
    elif(a == "gun" and  b == "snake"):
        print("You Lost :(")
    elif(a == "snake" and b == "gun"):
        print("You Won!! :)")
    elif(a == "gun" and b == "water"):
        print("You Won!! :)")
    elif(a == "water" and b == "snake"):
        print("You Won!! :)")
    if(a == b):
        print("Draw!!")




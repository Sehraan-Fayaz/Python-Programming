age = int(input("Enter your age: "))
if(age>=18):
 print("You are eligible to vote!")
elif(age<0):
 print("You are entering an invalid negative age")
elif(age==0):
 print("Your are entering 0 which is not valid ")
else:
 print("You are not eligible ")

print("End of program")
age = int(input("Enter your age: "))

 # if number 1
if(age%2==0): # we can add many if's not necassarily followed by an else 
 print("Age is Even")
 #End of if 1

 # if number 2
if(age>=18):
 print("You are eligible to vote!")
elif(age<0):
 print("You are entering an invalid negative age")
elif(age==0):
 print("Your are entering 0 which is not valid ")
else:
 print("You are not eligible ")
#End of if 2

print("End of program") # This is not in the the ladder so this is printed seperately
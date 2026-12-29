#check the grade of a student

# a  = int(input("Enter the marks: "))

# if(a<50):
#     print("Fail")
# elif(a>=50 and a<=60):
#     print("Grade D")
# elif(a>60 and a<=70):
#     print("Grade C")
# elif(a>70 and a<=80):
#     print("Grade B")
# elif(a>80 and a<=90):
#     print("Grade A")
# else:
#     print("Grade A+")

#Method 2 and simple

a  = int(input("Enter the marks: "))

if(a<50):
    grade = "fail"
elif(a>=50 and a<=60):
    grade = "D"
elif(a>60 and a<=70):
    grade = "C"
elif(a>70 and a<=80):
    grade = "B"
elif(a>80 and a<=90):
    grade = "A"
else:
    grade = "A+"

print("Grade is :", grade)
a = 31 #a type is a built-in function in Python that returns the type of an object. It can be used to check the data type of a variable or value.
t = type(a)
print(t)

b = "32.4"
# z= float(b)
c = type(b)
print(c)

b = "32.4"
z= float(b) #we can change the type of a variable using type casting. In this case, we are converting the string variable b to a float variable z using the float() function.
c = type(z)
print(c)

b = float("32.4")
c = type(b)
print(c)
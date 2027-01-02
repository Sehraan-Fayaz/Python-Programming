# Functions can also accept arguments, which are values passed to the function when it is called.
# arguments allow you to provide input to the function, making it more flexible and reusable.

def greet(name,greets):
    print("Hello", name)
    print(greets)

greet(input("Enter name: "), "welcome") #passing arguments to the "greet" function and taking input from the user for the "name" parameter
# greet(input("Enter name: "), "welcome")
# greet(input("Enter name: "), "welcome")
# greet(input("Enter name: "), "welcome")

# Returning values from functions allows you to send data back to the caller, enabling further processing or use of the result.
# return is a keyword used to specify the value that a function should return when it is called.
# The return statement can be used to exit a function and return a value to the caller.

def add_numbers(num1, num2):

    result = num1 + num2

    return result #this line returns the sum of num1 and num2 to the caller
# The difference between print and return is that print displays the output to the console, while return sends the value back to the caller for further use or processing.
# We can call the add_numbers function and store the returned value in a variable for later use or print it directly.

#  example:
sum = add_numbers(5, 10) # storing the returned value in a variable
print(sum) # printing the stored value

# print(add_numbers(5, 10)) #printing the returned value from the add_numbers function
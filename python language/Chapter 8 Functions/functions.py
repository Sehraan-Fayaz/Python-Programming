''' Functions are the building blocks of Python programs. They allow you to encapsulate code into reusable blocks, 
making your code more organized and easier to maintain. 
Functions can take inputs (parameters), perform operations, and return outputs (results).
They can be defined using the `def` keyword, followed by the function name and parentheses().
Inside the parentheses, you can specify parameters that the function can accept. 
The body of the function contains the code that will be executed when the function is called.
function call is done by using the function name followed by parentheses, optionally passing arguments if the function requires them.
We can call a function multiple times, and it will execute the same block of code each time, allowing for code reuse and modularity.'''

# Function definition
def sum():
    #This function takes two numbers as input and returns their sum.
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = num1 + num2
    print("The sum of", num1, "and", num2, "is:", result)

sum()  # Calling the sum function to execute it
sum() # Calling the sum function again to demonstrate reusability
sum()
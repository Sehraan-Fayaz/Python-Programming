# recursion is a programming technique where a function calls itself to solve a problem.
# it is often used to solve problems that can be broken down into smaller, similar subproblems.
# the function typically has a base case that stops the recursion, and a recursive case that calls itself with modified parameters.

def countdown(n):
    if n == 0:
        return 
    print (n)
    countdown(n-1)

countdown(int(input("Enter the number: ")))

# factorial


def factorial(n): # Definition
    if (n == 1 or n == 0): # Base case
     
     return 1 # returns 1 if 0 0r 1 is encountered
    
    return  n* factorial(n-1) # Recursive case
f = int(input("Enter the number: ")) # Takes input from the user and stores returned value in f

fact = factorial(f) # Call

print(f"Factorial of number is ",fact)
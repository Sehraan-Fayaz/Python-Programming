# For loop in python
# For loop is used to iterate over a sequence (list, tuple, string, etc.) or other iterable objects.
# For loop is used when we know the number of iterations in advance.
# For loop has two parts: the sequence and the body of the loop. The sequence is the iterable object that we want to iterate over, 
# and the body of the loop is the block of code that we want to execute for each item in the sequence.
# different from while loop, for loop does not require an index variable to keep track of the number of iterations.
# for loop automatically keeps track of the number of iterations and stops when it reaches the end of the sequence.

for i in range(1,11): #range is a built-in function that generates a sequence of numbers. It takes three arguments: start, stop, and step.
    print(i)

for i in range(1,50,3): # (start, stop, step). step is optional. if step is not provided, it will take the default value of 1.
    print(i)

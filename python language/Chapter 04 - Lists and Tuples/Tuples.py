# unlike lists, tuples are immutable sequences, typically used to store collections of heterogeneous data (where the precise degree of similarity will vary by application).
# means that once a tuple is created, its elements cannot be modified, added, or removed. This immutability makes tuples more efficient in terms of memory and performance compared to lists.

t1 = (1,3,67,"sehraan", "apple", 3.14, True) # It can store different types of data in a single tuple
print(t1)
print(type(t1)) # Printing the type of the tuple


# the importance of tuples is that they can be used as keys in dictionaries, while lists cannot. 
# This is because tuples are hashable, meaning that their contents cannot be changed after they are created, 
# while lists are not hashable, meaning that their contents can be changed after they are created.

# tuples shows error when we try to modify them, unlike lists which can be modified after they are created.
# example of trying to modify a tuple:
# try:
#     t1[0] = 2 
              # Trying to modify the first element of the tuple. This will raise a TypeError because tuples are immutable.
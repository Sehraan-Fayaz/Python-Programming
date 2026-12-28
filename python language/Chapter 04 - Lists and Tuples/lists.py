# Lists are mutable sequences, typically used to store collections of homogeneous items (where the precise degree of similarity will vary by application). 
# Lists are one of the most versatile data structures in Python and can be used to implement stacks, queues, and other abstract data types.


L1 = ["sehran", "Apple", 2.334, 3.14, 5, 6, 7, 8, True] # It can store different types of data in a single list
print(L1)
print(L1[0]) # Accessing the first element of the list by index

L1[0] = "Fayaz" # Modifying the first element of the list. we can change the value of an element in a list by assigning a new value to it using its index.
                # thus unlike strings, lists are mutable, meaning that their elements can be changed after they are created.
print(L1[0]) # Accessing the modified first element of the list

#slicing is a technique used to extract a portion of a list by specifying a range of indices.
print(L1[1:4]) # Accessing a slice of the list from index 1 to 3 (4 is not included)
# Unlike strings, lists are mutable, meaning that their contents can be changed after they are created.
# This allows for a variety of methods that can modify the list in place.
# Meaning that strings when created cannot be changed, but lists can be modified after they are created.
# This is the most important difference between strings and lists in Python.

l1 = ["apple", "banana", "cherry"]
print(l1)

l1.append("orange") # Adding an element to the end of the list using the append() method
print(l1)
#some other important methods of lists are:

l1.insert(1, "kiwi") # Inserting an element at a specific index using the insert() method
print(l1)

l1.remove("banana") # Removing an element from the list using the remove() method
print(l1)

l1.pop() # Removing the last element from the list using the pop() method
print(l1)

l1.pop(2) # Removing an element at a specific index using the pop() method
print(l1)

# we can return the popped element by assigning it to a variable
popped_element = l1.pop(1) # Removing an element at a specific index and returning it using the pop() method
print(popped_element) # Printing the popped element

l2 = [3, 1, 4, 2] # Creating a new list with unsorted elements
l2.sort() # Sorting the elements of the list in ascending order using the sort() method
print(l2)

l2.reverse() # Reversing the order of elements in the list using the reverse() method
print(l2)

l1.clear() # Removing all elements from the list using the clear() method
print(l1)



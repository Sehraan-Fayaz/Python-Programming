# there are mainly 4 methods in tuples
t1 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10,100) # Creating a tuple with elements from 1 to 10
print(t1.count(5)) # Counting the number of occurrences of the element 5 in the tuple using the count() method

print(t1.index(7)) # Finding the index of the first occurrence of the element 7 in the tuple using the index() method   

print(len(t1)) # Getting the length of the tuple using the len() function

print(max(t1)) # Getting the maximum value in the tuple using the max() function

# also concatenation and repetition can be done with tuples
t2 = (11, 12, 13) # Creating another tuple with elements 11, 12, and 13
print(t1 + t2) # Concatenating the two tuples using the + operator      

print(t1 * 2) # Repeating the elements of the tuple twice using the * operator

print(t1[2:5]) # Accessing a slice of the tuple from index 2 to 4 (5 is not included)

print(t1[::-1]) # Reversing the tuple using slicing with a step of -1

#membership operator can be used to check if an element is present in the tuple or not
print(2 in t1) # Checking if the element 2 is present in the tuple using the in operator
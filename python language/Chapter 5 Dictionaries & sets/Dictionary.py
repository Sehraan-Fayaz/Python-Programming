# Dictionary is a data structure that stores key-value pairs. It allows for efficient retrieval, insertion, and deletion of values based on their associated keys. 
# In Python, dictionaries are implemented as hash tables, which provide average-case constant time complexity for these operations.
# the keys in a dictionary must be unique and immutable (e.g., strings, numbers, tuples), while the values can be of any data type and can be duplicated.
# dictionaries are commonly used for tasks such as counting occurrences of items, mapping relationships between data, and implementing associative arrays.
# properties of dictionaries include:
# 1. Unordered: Dictionaries do not maintain any order of the key-value pairs.
# 2. Mutable: Dictionaries can be modified after creation by adding, updating, or removing key-value pairs.
# 3. Dynamic: Dictionaries can grow or shrink in size as needed.
# 4. Key uniqueness: Each key in a dictionary must be unique; if a duplicate key is added, the existing value will be overwritten.

marks = { "keys": "values",
          "sehran": 90,
          "ali": 85, "ahmad": 95}
a = len(marks)  # Returns the number of key-value pairs in the dictionary
print(a)

print(marks, type(marks))

print(marks["sehran"])  # Accessing value using key


# Sets
# A set is an unordered collection of unique elements and are unindexed.
# Sets are mutable, meaning you can add or remove elements from them.
# Sets are useful for eliminating duplicate values from a list or other iterable.
# Sets are also useful for performing mathematical operations like union, intersection, and difference.
# Sets are created using curly braces {} or the set() constructor.
# If you want to create an empty set, you must use the set() constructor, as {} creates an empty dictionary.

fruits = {"apple", "banana", "orange", "apple"}  # Duplicate values are automatically removed

a = len(fruits)  # Returns the number of unique elements in the set with removed duplicates
print(a)

print(fruits)

# Adding elements to a set
fruits.add("grape")
print(fruits)

# Removing elements from a set
fruits.remove("banana")
print(fruits)

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))  # Union: all elements from both sets
print(set1.intersection(set2))  # Intersection: common elements between both sets
print(set1.difference(set2))  # Difference: elements in set1 but not in set2

#subset
set3 = {1, 2}
print(set3.issubset(set1))  # Checks if set3 is a subset of set1
#superset
print(set1.issuperset(set3))  # Checks if set1 is a superset of set3 superset means that set1 contains all elements of set3 and possibly more.
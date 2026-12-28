name  = "sehraan"
print(name)

name  = "sehraan"
index = name[1:3] # this will print from index 1 to index 3 (not including index 3)
print(index)

name  = "sehraan"
index = name[2:] # this will print from index 2 to the end of the string
print(index)

# slicing is a way to extract a portion of a string by specifying the start and end indices. 
#The syntax for slicing is: string[start:end], where 'start' is the index of the first character to include, 
# and 'end' is the index of the first character to exclude.###
name  = "sehraan"
index = name[::3] # this will print every 3rd character in the string
print(index)

name  = "sehraanfayaz"
index = name[1:6:2] # this will print from index 1 to index 6 (not including index 6) and will take every 2nd character in that range
print(index)

name  = "sehraan"
index = name[::-1] # this will print the string in reverse order
print(index)

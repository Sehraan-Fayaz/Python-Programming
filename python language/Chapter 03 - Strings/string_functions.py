name = "sehraanfayaz"
print(len(name)) # this will print the length of the string

print(name.capitalize())
print(name.upper())
print(name.lower())

name2 = "  sehraaan  "
print(name2.strip())
#other string methods include:
# name.count(substring) - counts the number of occurrences of a substring in the string
print(name.count("a"))
# name.find(substring) - returns the index of the first occurrence of a substring in the string, or -1 if not found
print(name.find("fayaz"))
# name.replace(old, new) - replaces all occurrences of a substring with a new substring
print(name.replace("sehraan","fayaz"))
# name.split(separator) - splits the string into a list of substrings based on a separator
print(name.split("a"))
# methods of dictionary
marks = { "sehran": 90, "ali": 85, "ahmad": 95}

print(marks.keys())  # Returns a view object of keys

print(marks.values())  # Returns a view object of values

print(marks.items())  # Returns a view object of key-value pairs in the form of tuples

print(marks.get("ali"))  # Returns the value associated with the key "ali"

print(marks.pop("ahmad"))  # Removes the key-value pair with the key "ahmad" and returns its value

print(marks.popitem())  # Removes and returns the last inserted key-value pair as a tuple 
# difference between pop and popitem is that pop removes a specific key-value pair based on the provided key, 
# while popitem removes the last inserted key-value pair regardless of the key.

marks.update({"ali": 88, "sehran": 92, "shahid": 80})  # Updates the values of existing keys or adds new key-value pairs and add a new key-value pair with the key "shahid"
print(marks)
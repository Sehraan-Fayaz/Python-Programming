#write a python program to print the contents of a directory using the os module search online for the function that uses it
import os

directory = "/"

contents = os.listdir(directory)

for item in contents:
    print(item)
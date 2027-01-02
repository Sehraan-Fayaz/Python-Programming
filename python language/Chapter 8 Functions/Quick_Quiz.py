# Greet a user with "Good day" using their name and ask them a question about their favorite color using functions.

def greet():
    a  = input("Enter you name: ")
    print("Good day", a)
    print("What is your favourite colour?")
    b  = input("Enter your favourite colour: ")
    print(f"Hello {a} your favourite colour is {b}")

greet()
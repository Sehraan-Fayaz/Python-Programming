def greet(name,greets="Thank you for visiting"): # the argument is defaulted to "Thank you for visiting" if no value is provided for the greets parameter
    print("Hello", name)
    print(greets)

greet(input("Enter name: ")) # No argument is provided for the greets parameter, so it will use the default value "Thank you for visiting"
greet(input("Enter name: "),"Welcome") # but if we pass an argument for the greets parameter, it will override the default value and use the provided value instead.

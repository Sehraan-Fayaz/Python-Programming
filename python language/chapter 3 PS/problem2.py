a = input("Enter your name:")
b = input("Enter todays date:")

print(f"Dear {a}\nYou are selected! {b}")

#second way 
letter  = '''Dear <|name|>
you are selected 
<|date|>'''
print(letter.replace("<|name|>",a).replace("<|date|>",b))

# write a program to translate hindi words into english using dictionary and a method to get the english meaning of the hindi word.

Dict = {"Naam": "Name",
        "kya": "what",
        "kar": "are",
        "tum": "you",
        "rahe": "doing"}

a = input("Enter the hindi word:")
print(Dict.get(a))
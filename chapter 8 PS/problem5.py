l = []
for i in range (4):
    a = input("Enter the elements: ")
    l.append(a)
print("Original list: ", l)

a1 = input("Enter the element you want to pop: ")

def remove(l,word):
    for item in l:
        l.remove(word)
        return l

print(remove(l,a1))



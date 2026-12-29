#spam comments detection
p1 = "buy now"
p2 = "click here"
p3 = "free"

comment = input("Enter your comment: ")
if((p1 in comment) or (p2 in comment) or (p3 in comment)):
    print("IS Spam")
else:
    print("Not spam")     

# Method 2

# p1 = ["buy now", "click here", "subscribe", "free", "limited offer"]
# a = input("Enter your comment: ")

# if any(word in a for word in p1):
#     print("Is Spam")
# else:
#     print("Not Spam")



#if given post talks about sehran or not

post = input("Enter your post: ")

name = "sehran".lower()
if(name in post.lower()): #use lower() function in both name and post to make both lower first so even if it types in upper bounf it is detected 
    print("Talks about sehran")
else:
    print("Not talikng about sehran")
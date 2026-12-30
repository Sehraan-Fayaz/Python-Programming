# The pass statement is used as a placeholder when a statement is required syntactically, but you don't want any command or code to execute.
for i in range(1,11):
    if i == 5:
        pass  # This will do nothing
    
i = 1
while (i < 11):
    print(i)
    i += 1
# Break
# The break statement is used to exit a loop prematurely.
# When the break statement is encountered inside a loop, the loop is terminated immediately and the program control resumes at the next statement following the loop.
for i in range(1,11):
    if i == 5:
        break
    print(i)
print("Loop ended.")

# Continue
# The continue statement is used to skip the rest of the code inside a loop for the current iteration only.
# When the continue statement is encountered inside a loop, the loop skips the current iteration and moves to the next iteration.
for i in range(1,11):
    if i == 5:
        continue
    print(i)
print("Loop ended.")
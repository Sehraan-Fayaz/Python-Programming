#There are mainly 7 types of operators in python. They are:
#1. Arithmetic Operators
#2. Comparison Operators
#3. Logical Operators
#4. Assignment Operators
#5. Identity Operators
#6. Membership Operators
#7. Bitwise Operators
a = 10
b = 5
#1. Arithmetic Operators: These operators are used to perform mathematical operations like addition, subtraction, multiplication, division, etc. 
print("The arithmetic operators in Python are:")

print("Addition:", a + b) #Addition operator (+)
print("Subtraction:", a - b) #Subtraction operator (-)
print("Multiplication:", a * b) #Multiplication operator (*)
print("Division:", a / b) #Division operator (/)
print("Modulus:", a % b) #Modulus operator (%) the modulus operator returns the remainder of the division of two numbers.
print("Exponentiation:", a ** b) #Exponentiation operator (**) the exponentiation operator raises the first number to the power of the second number.
print("Floor Division:", a // b) #Floor Division operator (//) the floor division operator returns the largest integer less than or equal to the division of two numbers.

#2.comparison Operators: These operators are used to compare two values and return a boolean value (True or False) based on the comparison.
print("The comparison operators in Python are:")

print("Equal:", a == b) #Equal operator (==)
print("Not Equal:", a != b) #Not Equal operator (!=)
print("Greater Than:", a > b) #Greater Than operator (>)
print("Less Than:", a < b) #Less Than operator (<)
print("Greater Than or Equal:", a >= b) #Greater Than or Equal operator (>=)
print("Less Than or Equal:", a <= b) #Less Than or Equal operator (<=)

#3. Logical Operators: These operators are used to combine conditional statements and return a boolean value (True or False) based on the logical operation.
print("The logical operators in Python are:")

print("Logical AND:", a > 5 and b < 10) #Logical AND operator (and) the logical AND operator returns True if both conditions are True, otherwise it returns False.
print("Logical OR:", a > 5 or b < 10) #Logical OR operator  (or) the logical OR operator returns True if at least one of the conditions is True, otherwise it returns False.
print("Logical NOT:", not(a > 5 and b < 10)) #Logical NOT operator (not) the logical NOT operator returns True if the condition is False, and it returns False if the condition is True.

#4. Assignment Operators: These operators are used to assign values to variables.
print("The assignment operators in Python are:")
a = 10
b = 5

print("Assignment:", a) #Assignment operator (=) the assignment operator assigns the value on the right to the variable on the left.
a += 3
print("Add and Assign:", a) #Add and Assign operator (+=) the add and assign operator adds the value on the right to the variable on the left and assigns the result to the variable on the left.
b -= 2
print("Subtract and Assign:", b) #Subtract and Assign operator (-=) the subtract and assign operator subtracts the value on the right from the variable on the left and assigns the result to the variable on the left.
a *= 4
print("Multiply and Assign:", a) #Multiply and Assign operator (*=) the multiply and assign operator multiplies the variable on the left by the value on the right and assigns the result to the variable on the left.
a /= 2
print("Divide and Assign:", a) #Divide and Assign operator (/=) the divide and assign operator divides the variable on the left by the value on the right and assigns the result to the variable on the left.  

#4. identity Operators: These operators are used to compare the memory locations of two objects.
print("The identity operators in Python are:")
print("Is:", a is b) #Is operator (is) the is operator checks if two variables refer to the same object in memory.
print("Is Not:", a is not b) #Is Not operator (is not) the is not operator checks if two variables do not refer to the same object in memory.

#5. Membership Operators: These operators are used to test if a value is present in a sequence (like a list, tuple, or string).
print("The membership operators in Python are:")

print("In:", 5 in [1, 2, 3, 4, 5]) #In operator (in) the in operator checks if a value is present in a sequence.
print("Not In:", 5 not in [1, 2, 3, 4, 5]) #Not In operator (not in) the not in operator checks if a value is not present in a sequence.

#7. Bitwise Operators: These operators are used to perform bit-level operations on binary numbers.
print("The bitwise operators in Python are:")

# Reset integer values because `a /= 2` from assignment operators makes `a` a float.
a = 10
b = 5

print("Bitwise AND:", a & b) #Bitwise AND operator (&) the bitwise AND operator performs a bit-level AND operation on the binary representations of the two operands. 
# it returns a new integer where each bit is set to 1 if both corresponding bits of the operands are 1, otherwise it is set to 0.
print("Bitwise OR:", a | b) #Bitwise OR operator (|) the bitwise OR operator performs a bit-level OR operation on the binary representations of the two operands.
# it returns a new integer where each bit is set to 1 if at least one of the corresponding bits of the operands is 1, otherwise it is set to 0.
print("Bitwise XOR:", a ^ b) #Bitwise XOR operator (^) the bitwise XOR operator performs a bit-level XOR operation on the binary representations of the two operands. 
# it returns a new integer where each bit is set to 1 if the corresponding bits of the operands are different, otherwise it is set to 0.
print("Bitwise NOT:", ~a) #Bitwise NOT operator (~) the bitwise NOT operator performs a bit-level NOT operation on the binary representation of the operand. 
# it returns a new integer where each bit is inverted (0 becomes 1 and 1 becomes 0).
print("Left Shift:", a << 1) #Left Shift operator (<<) the left shift operator shifts the bits of the left operand to the left by the number of positions specified by the right operand.
# it returns a new integer where the bits are shifted to the left and the empty positions on the right are filled with 0s.
print("Right Shift:", a >> 1) #Right Shift operator (>>) the right shift operator shifts the bits of the left operand to the right by the number of positions specified by the right operand.
# it returns a new integer where the bits are shifted to the right and the empty positions on the left are filled with 0s.
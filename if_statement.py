# If condition in python

# 1. Basic if statement
x = 10
if x > 5:
    print("1. x is greater than 5")

# 2. if-else statement
x = 3
if x > 5:
    print("2. x is greater than 5")
else:
    print("2. x is not greater than 5")

# 3. if-elif-else chain
x = 5
if x > 5:
    print("3. x is greater than 5")
elif x == 5:
    print("3. x is equal to 5")
else:
    print("3. x is less than 5")

# 4. Nested if statements
x = 10
if x > 5:
    if x < 20:
        print("4. x is between 5 and 20")

# 5. Ternary conditional operator
x = 10
result = "even" if x % 2 == 0 else "odd"
print(f"5. x is {result}")

# 6. Logical operators
x = 7
if x > 5 and x < 10:
    print("6. x is between 5 and 10 (using and)")

if x < 5 or x > 10:
    print("6. x is not between 5 and 10 (using or)")

if not x == 5:
    print("6. x is not 5 (using not)")

# 7. Using 'in' and 'not in'
colors = ["red", "blue", "green"]
if "blue" in colors:
    print("7. Blue is in the list")

if "yellow" not in colors:
    print("7. Yellow is not in the list")

# 8. Comparisons
a = 10
b = 20
print("8. a == b:", a == b)
print("8. a != b:", a != b)
print("8. a < b:", a < b)
print("8. a > b:", a > b)
print("8. a <= b:", a <= b)
print("8. a >= b:", a >= b)

# 9. Identity: 'is' and 'is not'
a = None
if a is None:
    print("9. a is None")

if a is not None:
    print("9. a is not None")

# 10. Using 'pass'
x = 10
if x > 5:
    pass  # Placeholder for future logic

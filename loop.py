# Loop in python

print("1. For Loop with range:")
for i in range(5):
    print(i)  # 0 to 4

print("\n2. For Loop with range start/stop/step:")
for i in range(1, 10, 2):
    print(i)  # 1, 3, 5, 7, 9

print("\n3. For Loop through a list:")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

print("\n4. For Loop through a dictionary:")
person = {"name": "Alice", "age": 30}
for key, value in person.items():
    print(f"{key}: {value}")

print("\n5. For Loop with index using enumerate():")
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(index, color)

print("\n6. While Loop:")
x = 0
while x < 5:
    print(x)
    x += 1

print("\n7. Infinite While Loop with break (type 'exit' to stop):")
# Commented out to avoid actual infinite loop during run
# while True:
#     user_input = input("Type 'exit' to stop: ")
#     if user_input == "exit":
#         break

print("\n8. Break Statement in For Loop:")
for i in range(10):
    if i == 3:
        break
    print(i)

print("\n9. Continue Statement in For Loop:")
for i in range(5):
    if i == 2:
        continue
    print(i)

print("\n10. Else with For Loop (completes):")
for i in range(3):
    print(i)
else:
    print("Loop completed successfully")

print("\n11. Else with For Loop (breaks):")
for i in range(3):
    if i == 1:
        break
else:
    print("You won't see this")

print("\n12. Looping multiple iterables with zip():")
names = ["Alice", "Bob"]
scores = [85, 92]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

print("\n13. List Comprehension:")
squares = [x**2 for x in range(5)]
print(squares)

# List creation
fruits = ['apple', 'banana', 'cherry']
print("Initial list:", fruits)

# Accessing elements
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# Updating elements
fruits[1] = 'blueberry'
print("After update:", fruits)

# Adding elements
fruits.append('orange')
print("After append:", fruits)

fruits.insert(1, 'kiwi')
print("After insert:", fruits)

# Removing elements
fruits.remove('apple')
print("After remove:", fruits)

popped = fruits.pop()
print("After pop:", fruits)
print("Popped item:", popped)

# List slicing
print("Slice [1:3]:", fruits[1:3])

# List concatenation
more_fruits = ['grape', 'melon']
combined = fruits + more_fruits
print("Combined list:", combined)

# Checking existence
print("banana in list?", 'banana' in fruits)
print("kiwi in list?", 'kiwi' in fruits)

# Looping through a list
for fruit in fruits:
    print("Fruit:", fruit)

# List length
print("Number of fruits:", len(fruits))

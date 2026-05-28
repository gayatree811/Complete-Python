

# Creating Lists
numbers = [1, 2, 3, 4, 5]
names = ["Gayatri", "Riya", "Aman"]

print(numbers)
print(names)


# List Datatype
print(type(numbers))


# Accessing Elements
fruits = ["apple", "banana", "mango"]

print(fruits[0])
print(fruits[1])
print(fruits[-1])


# List Slicing
print(fruits[0:2])
print(fruits[1:])
print(fruits[:2])


# Change List Item
fruits[1] = "orange"

print(fruits)


# Add Element using append()
fruits.append("grapes")

print(fruits)


# Insert Element
fruits.insert(1, "kiwi")

print(fruits)


# Extend List
more_fruits = ["papaya", "pineapple"]

fruits.extend(more_fruits)

print(fruits)


# Remove Element
fruits.remove("orange")

print(fruits)


# Remove Last Element using pop()
fruits.pop()

print(fruits)


# Remove Element by Index
fruits.pop(1)

print(fruits)


# Delete Element
numbers = [10, 20, 30, 40]

del numbers[2]

print(numbers)


# Clear List
data = [1, 2, 3]

data.clear()

print(data)


# List Length
nums = [1, 2, 3, 4, 5]

print(len(nums))


# Check Item Exists
colors = ["red", "blue", "green"]

print("red" in colors)
print("yellow" in colors)


# Loop Through List
animals = ["cat", "dog", "lion"]

for animal in animals:
    print(animal)


# List Concatenation
list1 = [1, 2]
list2 = [3, 4]

print(list1 + list2)


# Repeat List
print([1, 2] * 3)


# Sort List
numbers = [5, 2, 1, 4, 3]

numbers.sort()

print(numbers)


# Reverse Sort
numbers.sort(reverse=True)

print(numbers)


# Reverse List
numbers.reverse()

print(numbers)


# Copy List
a = [1, 2, 3]

b = a.copy()

print(b)


# Count Elements
nums = [1, 2, 2, 3, 2]

print(nums.count(2))


# Find Index
letters = ["a", "b", "c"]

print(letters.index("b"))


# Nested List
matrix = [
    [1, 2],
    [3, 4]
]

print(matrix)
print(matrix[0])
print(matrix[1][1])


# Sum of List
numbers = [10, 20, 30]

print(sum(numbers))


# Maximum and Minimum
nums = [4, 7, 1, 9]

print(max(nums))
print(min(nums))


# User Input List
numbers = input("Enter numbers separated by space: ").split()

print(numbers)


# Convert Input to Integer List
numbers = list(map(int, input("Enter numbers: ").split()))

print(numbers)


# List Comprehension
squares = [x*x for x in range(1, 6)]

print(squares)


# Even Numbers using List Comprehension
evens = [x for x in range(1, 11) if x % 2 == 0]

print(evens)


# Empty List
empty = []

print(empty)


# Mixed Datatype List
mixed = [1, "Python", 3.5, True]

print(mixed)


# Merge Two Lists
a = [1, 2]
b = [3, 4]

a.extend(b)

print(a)


# Remove Duplicate Elements
nums = [1, 2, 2, 3, 4, 4]

unique = list(set(nums))

print(unique)


# Reverse using Slicing
numbers = [1, 2, 3, 4]

print(numbers[::-1])


# Find Largest Number
nums = [10, 45, 22, 99]

largest = max(nums)

print(largest)


# Find Smallest Number
smallest = min(nums)

print(smallest)
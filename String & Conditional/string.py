

# Creating Strings
name = "Gayatri"
city = 'Bhubaneswar'

print(name)
print(city)


# String Datatype
print(type(name))


# Multiline String
text = """Python is easy
and fun to learn"""

print(text)


# String Indexing
language = "Python"

print(language[0])   # P
print(language[1])   # y
print(language[-1])  # n


# String Slicing
print(language[0:3])   # Pyt
print(language[2:6])   # thon
print(language[:4])    # Pyth
print(language[1:])    # ython


# String Length
print(len(language))


# String Concatenation
first_name = "Gayatri"
last_name = "Parida"

full_name = first_name + " " + last_name

print(full_name)


# Repeating String
print("Hi " * 3)


# Uppercase and Lowercase
message = "Python Programming"

print(message.upper())
print(message.lower())


# Capitalize
print(message.capitalize())


# Title Case
print(message.title())


# Replace String
sentence = "I like Java"

new_sentence = sentence.replace("Java", "Python")

print(new_sentence)


# Find String
word = "Programming"

print(word.find("gram"))
print(word.find("z"))


# Check Startswith and Endswith
print(word.startswith("Pro"))
print(word.endswith("ing"))


# Strip Spaces
text2 = "   Hello Python   "

print(text2.strip())


# Split String
fruits = "apple,mango,banana"

print(fruits.split(","))


# Join String
words = ["Python", "is", "fun"]

print(" ".join(words))


# String Formatting
name = "Gayatri"
age = 20

print(f"My name is {name} and I am {age} years old")


# Taking String Input
user_name = input("Enter your name: ")

print("Hello", user_name)


# Checking Substring
sentence2 = "Python is easy"

print("easy" in sentence2)
print("Java" in sentence2)


# Escape Characters
print("Hello\nWorld")
print("Python\tProgramming")
print("She said \"Hello\"")


# Counting Characters
data = "banana"

print(data.count("a"))


# Reverse String using Slicing
text3 = "Python"

print(text3[::-1])


# String Comparison
a = "apple"
b = "banana"

print(a == b)
print(a != b)


# Removing Spaces
name2 = "  Gayatri  "

print(name2.strip())


# Convert String to List
letters = list("Python")

print(letters)


# Check Alphabet and Number
x = "Python"
y = "12345"

print(x.isalpha())
print(y.isdigit())

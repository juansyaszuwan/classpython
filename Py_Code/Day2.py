text1 = """Python is a powerful programming language. It's easy to learn
and versatile!
You can use Python for web development, data science, and
automation. The syntax is clean and readable.
This makes Python perfect for beginners and experts alike."""

word_count = len(text1.split())
char_count_no_spaces = len(text1.replace(" ", "").replace("\n", ""))
Char_count = len(text1)

print("Word count:", word_count)
print("Character count (no spaces):", char_count_no_spaces)
print("Character count (with spaces):", Char_count)

name = input("Enter your name: ")
age = input("Enter your age: ")
height = float(input("Enter your height in cm: "))

print("Name:", name)
print("Age:", age)
print("Height:", height, "cm")
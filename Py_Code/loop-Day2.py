# Multiplication Table Generator using Loop

# Get number from user
num = int(input("Enter a number to generate its multiplication table: "))

# Get range from user (optional, default is 10)
range_input = input("Enter the range (default is 20): ")
range_val = int(range_input) if range_input else 20

print(f"\n--- Multiplication Table of {num} ---\n")

# Loop to generate multiplication table
for i in range(1, range_val + 1):
    result = num * i
    print(f"{num} × {i} = {result}")

print("\n--- Table Complete ---\n")

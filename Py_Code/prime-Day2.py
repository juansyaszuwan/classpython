# Program to Find All Prime Numbers up to a Given Limit

# Set the limit
limit = 20

print(f"All prime numbers up to {limit}:\n")

# Loop through each number from 2 to limit
for num in range(2, limit + 1):
    is_prime = True
    
    # Check if num is prime by testing divisibility
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    
    # If is_prime is still True, print the number
    if is_prime:
        print(num, end=" ")

print("\n")

# Simple Quiz Program

# Initialize score
score = 0

# Question 1
print("Question 1: What is the capital of France?")
answer1 = input("Your answer: ").lower()
if answer1 == "paris":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The answer is Paris.")

print()

# Question 2
print("Question 2: What is 5 + 3?")
answer2 = input("Your answer: ")
if answer2 == "8":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The answer is 8.")

print()

# Question 3
print("Question 3: What is the largest planet in our solar system?")
answer3 = input("Your answer: ").lower()
if answer3 == "jupiter":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The answer is Jupiter.")

print()

# Display final score
print("=" * 30)
print(f"Quiz Complete! Your score: {score}/3")
print("=" * 30)

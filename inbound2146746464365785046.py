# Simple Mini Quiz Game
# Beginner Python Project
# This program asks the user simple questions and checks the answers

# Initialize score
score = 0

# Question 1
answer1 = input("1. What is the capital of the Philippines? ")
if answer1.lower() == "manila":
    print("Correct!")
    score += 1
else:
    print("Wrong. The correct answer is Manila.")

# Question 2
answer2 = input("2. What is 5 + 3? ")
if answer2 == "8":
    print("Correct!")
    score += 1
else:
    print("Wrong. The correct answer is 8.")

# Question 3
answer3 = input("3. What color is the sky on a clear day? ")
if answer3.lower() == "blue":
    print("Correct!")
    score += 1
else:
    print("Wrong. The correct answer is blue.")

# Question 4
answer4 = input("4. How many days are there in a week? ")
if answer4 == "7":
    print("Correct!")
    score += 1
else:
    print("Wrong. The correct answer is 7.")

# Question 5
answer5 = input("5. What is the largest planet in the solar system? ")
if answer5.lower() == "jupiter":
    print("Correct!")
    score += 1
else:
    print("Wrong. The correct answer is Jupiter.")

# Question 6
answer6 = input("6. What is the opposite of hot? ")
if answer6.lower() == "cold":
    print("Correct!")
    score += 1
else:
    print("Wrong. The correct answer is cold.")

# Display final score
print("Quiz finished!")
print("Your score:", score, "out of 6")
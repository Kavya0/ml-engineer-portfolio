# Day 1 - Python Basics 🚀
# Author: Kavya

# --- Hello World ---
print("Hello, Kavya 🚀")

# --- Simple Calculator ---
try:
    a = float(input("Enter first number: "))
    op = input("Enter operator (+,-,*,/): ").strip()
    b = float(input("Enter second number: "))

    if op == "+": 
        res = a + b
    elif op == "-": 
        res = a - b
    elif op == "*": 
        res = a * b
    elif op == "/":
        if b == 0: 
            raise ZeroDivisionError("Cannot divide by zero")
        res = a / b
    else:
        raise ValueError("Unsupported operator")

    print("Result:", res)
except Exception as e:
    print("Error:", e)

# --- Greeting ---
name = input("Enter your name: ").strip().title()
age_str = input("Enter your age: ").strip()
if not age_str.isdigit():
    print("Please enter a valid age (number).")
else:
    age = int(age_str)
    print(f"Hello {name}, you are {age} years old! 🚀")

# --- Bonus Mini-Game ---
import random
target = random.randint(1, 20)
print("\n🎲 Number Guessing Game (1-20)")
for tries in range(1, 7):
    guess = int(input("Your guess: "))
    if guess == target:
        print(f"Correct in {tries} tries! 🎉")
        break
    print("Too low" if guess < target else "Too high")
else:
    print("Out of tries! Target was", target)


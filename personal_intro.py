

# ============================================
# SECTION 1: WELCOME MESSAGE
# ============================================
print("=" * 50)
print("🎉 WELCOME TO THE PERSONAL INTRODUCTION PROGRAM! 🎉")
print("=" * 50)
print("\nLet me get to know you better...\n")

# ============================================
# SECTION 2: COLLECT USER INPUT (5 questions)
# ============================================
# Question 1: Name
name = input("📝 What is your name? ")

# Question 2: Age
age = input("📝 How old are you? ")

# Question 3: Hobby
hobby = input("📝 What is your favorite hobby? ")

# Question 4: Favorite Color
favorite_color = input("📝 What is your favorite color? ")

# Question 5: Dream Job
dream_job = input("📝 What is your dream job? ")

# ============================================
# SECTION 3: CREATE PERSONALIZED MESSAGE
# ============================================
print("\n" + "=" * 50)
print("✨ YOUR PERSONAL INTRODUCTION ✨")
print("=" * 50)

# Using f-strings to display the personalized message
print(f"\nHello {name}! 👋")
print(f"I see you are {age} years old - that's a great age!")
print(f"Your favorite hobby is {hobby} - that sounds fun! 🎯")
print(f"{favorite_color} is a beautiful color choice! 🎨")
print(f"A {dream_job}? That's an amazing career goal! 💼")

# ============================================
# SECTION 4: FUN FACT & CLOSING
# ============================================
print("\n" + "-" * 50)
print("📊 FUN FACT ABOUT YOU:")
print("-" * 50)

# Calculate future age (10 years from now)
# Convert age to number, add 10, then back to string for display
future_age = int(age) + 10
print(f"Did you know? In 10 years, you'll be {future_age} years old!")

# Create a fun sentence combining multiple inputs
print(f"So, {name} who loves {hobby} and dreams of being a {dream_job}...")
print("...you sound like an amazing person! 🌟")

print("\n" + "=" * 50)
print("Thanks for using the Personal Introduction Program!")
print("=" * 50)
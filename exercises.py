def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()
print("----------------------------------")

# Goal: Decide if a letter is a vowel or a consonant.
# Exercise 1

def check_letter():
    letter = 'a'  

    # Convert to lowercase for comparison
    l = letter.lower()
    if len(l) != 1 or not l.isalpha():
        print("Invalid input: please enter a letter.")
    elif l in 'aeiou':
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")
print("Ans1:")
check_letter()
print("--------------------------------------")

# Goal: Classify a number as even or odd.

def check_even_or_odd():
      
    num = 15

    if num % 2 == 0:
        print(f"{num} is even.")
    else:
        print(f"{num} is odd.")
print("Ans2:")
check_even_or_odd()
print("----------------------------------------------")

# Goal: Classify temperature. Print cold, warm, or hot based on the temperature.

def check_temperature():
    temp_c = 32  

    if temp_c < 15:
        print("Cold")
    elif 15 <= temp_c <= 29:
        print("Warm")
    else:
        print("Hot")
print("Ans3")
check_temperature()
print("--------------------------------------")

# Goal: Apply a simple discount if the amount is greater than or equal to 50. Change the amount to test your work.

def apply_discount():
    amount = 72.500 
    discount_rate = 0.10

    if amount >= 50:
        final_price = amount * (1 - discount_rate)
    else:
        final_price = amount

    print(f"Final price: {final_price:.2f}")
print("Ans4:")
apply_discount()
print("----------------------------------")

# Goal: Match the time to the part of day according to the rules below.

def determine_time_of_day():
    hour = 15 

    if 5 <= hour <= 11:
        print("Morning")
    elif 12 <= hour <= 16:
        print("Afternoon")
    elif 17 <= hour <= 20:
        print("Evening")
    elif (21 <= hour <= 23) or (0 <= hour <= 4):
        print("Night")
    else:
        print("Invalid hour: use 0–23.")
print("Ans5:")
determine_time_of_day()
print("-------------------------------")

# Goal: Convert score to letter grade using the rules below. Print the letter grade.

def check_grade():
    score = 85  

    if score < 0 or score > 100:
        print("Invalid score: use 0–100.")
    elif score >= 90:
        print("A")
    elif score >= 80:
        print("B")
    elif score >= 70:
        print("C")
    elif score >= 60:
        print("D")
    else:
        print("F")
print("Ans6:")
check_grade()
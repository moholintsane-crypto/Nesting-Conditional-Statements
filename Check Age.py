import datetime 

# Get User Input
birth_year = int(input("Enter your birth year: ")) # Convert input string to an integer

# Get Current Year dynamically
current_year = datetime.date.today().year

# Calculate Age
age = current_year - birth_year

# Print Output
print(f"You are approximately {age} years old.")

from datetime import date

def calculate_age(born):
    today = date.today()
    # Calculates age by subtracting birth year from current year, then
    # subtracts 1 if the birthday hasn't occurred this year yet.
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

# Prompt user for date of birth
# Example input format: YYYY, MM, DD
try:
    year = int(input("Enter birth year (YYYY): "))
    month = int(input("Enter birth month (MM): "))
    day = int(input("Enter birth day (DD): "))
    birth_date = date(year, month, day)

    age = calculate_age(birth_date)
    print(f"You are {age} years old.")

except ValueError:
    print("Invalid date entered. Please use valid numbers for year, month, and day.")

# Ask for user's age
age = int(input("Please enter your age: "))

# Check age requirement using conditional statements
if age >= 15:
    print("You are old enough to be in adulthood.")
else:
    print("You are not old enough to be in adulthood yet.") 

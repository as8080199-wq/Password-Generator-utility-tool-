import random
import string

def generate_password(length=12):
    # Combine lowercase, uppercase letters, digits, and punctuation
    all_characters = string.ascii_letters + string.digits + string.punctuation
    
    # Randomly pick characters from the pool
    password = "".join(random.choice(all_characters) for i in range(length))
    return password

# Ask user for length
print("🔐 Strong Password Generator")
try:
    user_length = int(input("Enter desired password length: "))
    if user_length < 4:
        print("Password should be at least 4 characters long for safety.")
    else:
        new_password = generate_password(user_length)
        print(f"Your generated password is: {new_password}")
except ValueError:
    print("Please enter a valid number for length.")

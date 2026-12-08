import re # reguler expression module 

def Check_Password_Strenght(password):
    
    # Check whether the password contains at least 8 characters
    if len(password) < 8:
        return "Weak: Password must contain at least 8 characters."

    # Check whether the password contains at least one numeric digit
    if not any(char.isdigit() for char in password):
        return "Weak: Add at least one numeric digit (0-9)."
    
    # Check whether the password contains at least one uppercase letter
    if not any(char.isupper() for char in password):
        return "Weak: Add at least one uppercase letter (A-Z)."

     # Define the list of accepted special characters
    pattern = r"""[!@#$%^&*()_=+\[\]{}|;:'",.<>/?`~\\–—•…§¶©°¿¡†‡€£¥₹¢₩₱₫฿₺₽-]"""

    # Check whether the password contains at least one special character
    if not re.search(pattern, password):
        return "Weak: Add at least one special character (e.g., @, #, $)."
    
    # Return success message if all five conditions are satisfied
    return "Strong: Excellent! Your password meets all five security requirements."

def Password_Checker():
    print("Wellcome to password strenght checker")           

    # Continuously accept passwords until the user exits
    while True:

        # Ask the user to enter a password
        password = input("Enter your password (or type 'exit' to quit): ")

        # Exit the application if the user types 'exit'
        if password.lower()=="exit":
            print(" Thank you for using this tool ")
            break

        result=Check_Password_Strenght(password)
        print(result)

if __name__ =="__main__":
    Password_Checker()        
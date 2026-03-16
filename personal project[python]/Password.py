# Get password input
password = input("Enter your password: ")

# Check the length 
if len(password) >= 8:
    print("Password is strong")
else:
    print("Password is too short")
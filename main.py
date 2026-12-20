username = input("Enter your name ")


if username.upper() == username:
    print("This format is not supported, disable CapsLock ")

elif username.lower() == username:
    print("This format is not supported")

else:
    print("The username is available")

    password = input("Enter a password ")

    if len(password) < 12:
        print("Password is too short, try another one")

    else:
        print("Available")
        
        msg = f"Thank you for choosing us, {username}! As a bonus, you will have 6% cashback for future purchases."
        print(msg)














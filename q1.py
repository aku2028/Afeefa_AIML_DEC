
username = input("Enter a username: ")

if username.strip() == "":
    print("Invalid username: The username must not contain only spaces.")
elif len(username) < 5:
    print("Invalid username: The username must contain at least 5 characters.")
elif username.lower() == "admin":
    print('Invalid username: The username must not be equal to "admin".')
else:
    print("Valid username:", username)
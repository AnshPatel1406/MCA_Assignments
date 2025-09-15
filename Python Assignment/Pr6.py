stored_username = "Ansh"
stored_password = "Patel"

username = input("Enter username: ")
password = input("Enter password: ")

if username == stored_username and password == stored_password:
    print("Login successful")
else:
    print("Invalid username or password")

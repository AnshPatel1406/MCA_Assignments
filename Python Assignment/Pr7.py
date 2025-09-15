import hashlib

def encrypt(password):
    return hashlib.sha256(password.encode()).hexdigest()

stored_username = "Ansh"
stored_password = encrypt("Ansh@123")

username = input("Enter username: ")
password = input("Enter password: ")

if username == stored_username and encrypt(password) == stored_password:
    print("Login successful")
else:
    print("Invalid username or password")

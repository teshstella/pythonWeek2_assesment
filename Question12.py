# Login Attempts
correct_password = "pass123"
attempts = 0

while attempts < 3:
    password = input("Enter password: ")
    if password == correct_password:
        print("Access granted")
        break
    else:
        print("Wrong password, try again")
        attempts += 1
else:
    print("Account locked.")

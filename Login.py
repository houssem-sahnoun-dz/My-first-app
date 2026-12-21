# Login System - By Houssem
# If you try 3 times wrong, it locks you

correct_user = "houssem"
correct_pass = "Algeria2026!"

tries = 0

while tries < 3:
    user = input("Username: ")
    password = input("Password: ")

    if user == correct_user and password == correct_pass:
        print("Welcome Houssem! Access Granted 🔓")
        break
    else:
        tries = tries + 1
        print("Wrong! You have", 3 - tries, "tries left")

if tries == 3:
    print("ACCOUNT LOCKED! Too many tries 🔒")

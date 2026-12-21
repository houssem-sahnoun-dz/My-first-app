print("=== Password Checker by Houssem ===")

password = input("Enter your password: ")

if len(password) < 8:
    print("Too short! Use 8+ characters")
elif password.isdigit():
    print("Too weak! Add letters")
else:
    print("Good password! Strong")

# Password Cracker Simulator - By Houssem
# Shows how fast a weak password can be cracked

password = input("Write a password to test: ")

# A hacker tries common passwords
common = ["12345", "password", "123456", "qwerty", "algeria", "houssem", "12345678", "admin"]

print("Hacker is trying to crack it...")

found = False
for guess in common:
    if guess == password:
        print("CRACKED! Your password is:", guess)
        print("Too weak! Change it NOW! ⚠️")
        found = True
        break

if not found:
    print("Not cracked! Good!")
    print("Your password is NOT in the common list. ✅")
    print("You are safe from basic attacks!")

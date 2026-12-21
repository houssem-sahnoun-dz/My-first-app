# Message Decryptor - By Houssem
# It unlocks the secret message

secret = input("Paste the encrypted message: ")
key = 3
message = ""

for letter in secret:
    if letter == " ":
        message = message + " "
    else:
        message = message + chr(ord(letter) - key)

print("Your original message is:")
print(message)
print("You unlocked it! 🔓")

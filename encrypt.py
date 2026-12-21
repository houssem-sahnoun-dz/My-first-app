# Message Encryptor - By Houssem
# It hides your message so no one can read it

message = input("Write your secret message: ")
key = 3
secret = ""

for letter in message:
    if letter == " ":
        secret = secret + " "
    else:
        secret = secret + chr(ord(letter) + key)

print("Your encrypted message is:")
print(secret)
print("No one can read it except you! 🔒")

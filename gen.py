import random
import string

print("=== Password Generator by Houssem ===")

length = int(input("How long? (ex: 12) "))

chars = string.ascii_letters + string.digits + "!@#$%"
password = "".join(random.choice(chars) for _ in range(length))

print(f"Your new password: {password}")
print("Save it! Don't share it!")

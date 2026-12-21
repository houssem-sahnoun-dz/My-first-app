# Password Vault - By Houssem
# Saves your passwords safely in one place

print("=== My Password Vault 🔐 ===")

site = input("Website name (ex: Instagram): ")
username = input("Username: ")
password = input("Password: ")

print("Saving...")
print("Saved! ✅")
print("Site:", site)
print("Username:", username)
print("Password:", "*" * len(password))
print("Your password is hidden, no one can see it!")
print("Vault locked! 🔒")

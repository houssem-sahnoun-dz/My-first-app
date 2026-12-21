# Bug Bounty Hunter - By Houssem
# First tool for a Bug Hunter

print("=== Bug Bounty Hunter 🎯 ===")
print("Hunting for bugs...")

website = input("Enter website to check (ex: google.com): ")

print("Checking:", website)
print("1. Checking if site uses HTTPS...")

if "https" in website:
    print("Good! Site uses HTTPS ✅")
else:
    print("WARNING! Site does NOT use HTTPS ⚠️")
    print("This could be a bug! Report it!")

print("2. Checking for admin page...")
print("Trying:", website + "/admin")
print("Trying:", website + "/login")

print("Scan done!")
print("Hunter Houssem, keep hunting! 🎯")

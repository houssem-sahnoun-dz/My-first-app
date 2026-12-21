# Phishing Scanner - By Houssem
# Checks if a website link looks suspicious

link = input("Paste the website link: ")

danger_words = ["free", "gift", "win", "login-free", "verify-now", "urgent"]

is_danger = False
for word in danger_words:
    if word in link.lower():
        is_danger = True

print("Checking...")
if is_danger:
    print("⚠️ WARNING! This link looks SUSPICIOUS! Do NOT click!")
    print("It could be Phishing!")
else:
    print("✅ This link looks OK, but always be careful!")
    print("Check twice before you click.")

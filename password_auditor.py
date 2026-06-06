import re

def load_common_passwords(filename="common_passwords.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return set(line.strip().lower() for line in file if line.strip())
    except FileNotFoundError:
        print(f"Warning: {filename} not found.")
        return set()

COMMON_PASSWORDS = load_common_passwords()

keyboard_patterns = [
    "qwerty",
    "asdfgh",
    "zxcvbn"
]

def audit_password(password):
	score = 0
	feedback = []
	
	if len(password) >= 12:
		score += 20
	else:
		feedback.append("Use at least 12 characters.")
		
	if len(password) >= 16:
		score += 10
		
	if re.search(r"[a-z]", password):
		score += 10
	else:
		feedback.append("Add lowercase letters.")
		
	if re.search(r"[A-Z]", password):
		score += 10
	else:
		feedback.append("Add uppercase letters.")
		
	if re.search(r"\d", password):
		score += 10
	else:
		feedback.append("Add numbers.")
		
	if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
		score += 15
	else:
		feedback.append("Add special symbols.")
		
	common_pattern_found = False
	
	for weak_pwd in COMMON_PASSWORDS:
		if weak_pwd in password.lower():
			feedback.append(
				f"Contains a common password pattern: {weak_pwd}"
			)
			common_pattern_found = True
			break
			
	if not common_pattern_found:
		score += 15
		
	keyboard_found = False
	
	for pattern in keyboard_patterns:
		if pattern in password.lower():
			feedback.append("Contains predictable keyboard pattern.")
			keyboard_found = True
			break
			
	if not keyboard_found:
		score += 10
		
	if re.search(r"(.)\1{3,}", password):
		feedback.append("Contains repeated characters.")
	else:
		score += 10
		
	if score < 40:
		rating = "Weak"
	elif score < 70:
		rating = "Moderate"
	elif score < 90:
		rating = "Strong"
	else:
		rating = "Very Strong"
			
	return {
		"score": score,
		"rating": rating,
		"feedback": feedback
	}
		
password = input("Enter Password: ")

result = audit_password(password)

print("\nPassword Audit Report")
print("-" * 25)
print("Score:", result["score"], "/100")
print("Rating:", result["rating"])

if result["feedback"]:
	print("\nRecommendations:")
	for item in result["feedback"]:
		print("-", item)

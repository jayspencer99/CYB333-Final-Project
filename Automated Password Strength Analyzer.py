#AUTOMATED PASSWORD STRENGTH ANALYZER
import re
import string
import getpass


# Common passwords that should be avoided
COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "123456789",
    "qwerty",
    "abc123",
    "admin",
    "letmein",
    "welcome",
    "iloveyou",
    "111111",
    "123123"
}


def check_password(password):

    score = 0
    suggestions = []
    weaknesses = []

    # 1. Check password length
    if len(password) >= 16:
        score += 3
    elif len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        weaknesses.append("Password is too short.")
        suggestions.append(
            "Increase your password length to at least 12 characters."
        )

    # 2. Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        weaknesses.append("No uppercase letters found.")
        suggestions.append(
            "Include uppercase letters (A-Z)."
        )

    # 3. Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        weaknesses.append("No lowercase letters found.")
        suggestions.append(
            "Include lowercase letters (a-z)."
        )

    # 4. Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        weaknesses.append("No numbers found.")
        suggestions.append(
            "Add numbers (0-9) to your password."
        )

    # 5. Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        weaknesses.append("No special characters found.")
        suggestions.append(
            "Include special characters such as !, @, #, or $."
        )

    # 6. Check commonly used passwords
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        weaknesses.append("Password is commonly used.")
        suggestions.append(
            "Avoid common passwords and easily guessed words."
        )

    # 7. Check repeated characters
    if re.search(r"(.)\1{2,}", password):
        score -= 2
        weaknesses.append("Contains three or more repeated characters.")
        suggestions.append(
            "Avoid repeating the same character multiple times."
        )

    # 8. Check predictable sequences
    predictable_patterns = [
        "1234", "abcd", "qwerty",
        "password", "1111", "0000"
    ]

    if any(pattern in password.lower()
           for pattern in predictable_patterns):
        score -= 2
        weaknesses.append("Contains a predictable pattern.")
        suggestions.append(
            "Avoid keyboard patterns and sequential characters."
        )

    # 9. Determine password strength
    if score <= 3:
        strength = "WEAK"
    elif score <= 6:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return strength, score, weaknesses, suggestions


def main():

    print("=" * 50)
    print("       AUTOMATED PASSWORD STRENGTH CHECKER")
    print("=" * 50)

    print("\nThis tool evaluates password security.")
    print("Your password will not be stored.")

    password = getpass.getpass(
        "\nEnter a password to evaluate: "
    )

    strength, score, weaknesses, suggestions = (
        check_password(password)
    )

    print("\n" + "=" * 50)
    print("           PASSWORD ANALYSIS REPORT")
    print("=" * 50)

    print(f"\nPassword Length: {len(password)} characters")
    print(f"Security Score: {score}/8")
    print(f"Strength Rating: {strength}")

    # Display security rating
    if strength == "WEAK":
        print("\n[!] Your password needs improvement.")
    elif strength == "MEDIUM":
        print("\n[!] Your password has moderate security.")
    else:
        print("\n[+] Your password meets the tool's basic checks.")

    # Display weaknesses
    print("\n--- Security Issues ---")

    if weaknesses:
        for issue in weaknesses:
            print("[-]", issue)
    else:
        print("No obvious weaknesses detected.")

    # Display suggestions
    print("\n--- Recommendations ---")

    if suggestions:
        for suggestion in suggestions:
            print("[+]", suggestion)
    else:
        print("Continue using unique passwords for each account.")

    print("\n" + "=" * 50)
    print("          PASSWORD CHECK COMPLETE")
    print("=" * 50)


if __name__ == "__main__":
    main()


import string
import secrets
import math

print("=" * 40)
print("     RANDOM PASSWORD GENERATOR")
print("          DecodeLabs Project 3")
print("=" * 40)

try:
    length = int(input("\nEnter password length (minimum 15): "))

    if length < 15:
        print("Error: Password length must be at least 15.")

    else:
        # Character groups
        uppercase = string.ascii_uppercase
        lowercase = string.ascii_lowercase
        digits = string.digits
        symbols = string.punctuation

        # Guarantee at least one from each group
        password_list = [
            secrets.choice(uppercase),
            secrets.choice(lowercase),
            secrets.choice(digits),
            secrets.choice(symbols)
        ]

        # Combine all available characters
        characters = uppercase + lowercase + digits + symbols

        # Generate remaining characters
        for _ in range(length - 4):
            password_list.append(secrets.choice(characters))

        # Securely shuffle characters
        secrets.SystemRandom().shuffle(password_list)

        # Convert list into string
        password = ''.join(password_list)

        # Calculate entropy
        entropy = length * math.log2(len(characters))

        # Display results
        print("\nPassword Generated Successfully!")
        print("-" * 40)
        print("Your Password:", password)
        print("Password Length:", len(password))
        print("Character Pool Size:", len(characters))
        print(f"Estimated Entropy: {entropy:.2f} bits")
        print("-" * 40)

except ValueError:
    print("Error: Please enter a valid whole number.")

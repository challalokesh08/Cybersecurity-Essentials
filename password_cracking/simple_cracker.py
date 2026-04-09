import hashlib

def crack_hash(target_hash, dictionary):
    for password in dictionary:
        # Convert password to SHA-256 hash
        guess_hash = hashlib.sha256(password.encode()).hexdigest()
        
        if guess_hash == target_hash:
            return password
    return None

# Example: SHA-256 hash for "password123"
target = "ef92b778bafe771e89245b89ec8c97243b77dc4a6b2c262078604d5380598858"
common_passwords = ["123456", "admin", "welcome", "password123", "qwerty"]

result = crack_hash(target, common_passwords)

if result:
    print(f"Hash cracked! The password is: {result}")
else:
    print("Password not found in dictionary.")

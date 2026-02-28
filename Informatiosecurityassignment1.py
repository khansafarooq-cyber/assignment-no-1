# Lab Assignment 1
# Course: Information Security
# Task: Caesar Cipher Implementation

# Function to encrypt the text using Caesar Cipher
def caesar_encrypt(text, shift):
    encrypted_text = ""  # Empty string to store encrypted result

    for char in text:  # Loop through each character

        # Check if character is uppercase letter
        if char.isupper():
            # Shift within range A-Z (65-90 in ASCII)
            encrypted_text += chr((ord(char) - 65 + shift) % 26 + 65)

        # Check if character is lowercase letter
        elif char.islower():
            # Shift within range a-z (97-122 in ASCII)
            encrypted_text += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            # If character is space or special character, keep it unchanged
            encrypted_text += char

    return encrypted_text


# Function to decrypt the text using Caesar Cipher
def caesar_decrypt(ciphertext, shift):
    decrypted_text = ""  # Empty string to store decrypted result

    for char in ciphertext:

        # Check if character is uppercase letter
        if char.isupper():
            decrypted_text += chr((ord(char) - 65 - shift) % 26 + 65)

        # Check if character is lowercase letter
        elif char.islower():
            decrypted_text += chr((ord(char) - 97 - shift) % 26 + 97)

        else:
            decrypted_text += char

    return decrypted_text


# Main Program
if __name__ == "__main__":
    message = input("Enter your message: ")
    shift_value = int(input("Enter shift value: "))

    encrypted = caesar_encrypt(message, shift_value)
    print("Encrypted Message:", encrypted)

    decrypted = caesar_decrypt(encrypted, shift_value)
    print("Decrypted Message:", decrypted)



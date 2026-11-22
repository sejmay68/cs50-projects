# This is a cryptography project written in Python, where the user can try various types of cryptography to encrypt and decrypt their message.
# Credits are given to the CS50 Duck Debugger for partial help with debugging and planning out this code. Some writing assistance was given as well.
qwerty_cipher = {
    'a': 'q', 'b': 'w', 'c': 'e', 'd': 'r', 'e': 't', 'f': 'y', 'g': 'u', 'h': 'i', 'i': 'o', 'j': 'p',
    'k': 'a', 'l': 's', 'm': 'd', 'n': 'f', 'o': 'g', 'p': 'h', 'q': 'j', 'r': 'k', 's': 'l', 't': 'z',
    'u': 'x', 'v': 'c', 'w': 'v', 'x': 'b', 'y': 'n', 'z': 'm'
}

# Add the section where the user is asked whether they want to encrypt or decrypt.
choice = input(
    "Would you like to encrypt or decrypt your message? ")
# Encryption lines
if choice.lower() == "encrypt":
    # Asks user for choice of cipher if the user wants to encrypt.
    encrypt = input(
        "Choose your cipher for encryption. The avaliable options are Caesar and Qwerty. Please enter your choice: ")

# If user selects Qwerty...

    if encrypt.lower() == "qwerty":
        message = input("Please enter the message to encrypt in Qwerty: ")
        encrypted_message = ""

        for char in message:
            if char.isalpha():
                if char.isupper():
                    encrypted_message += qwerty_cipher[char.lower()].upper()
                else:
                    encrypted_message += qwerty_cipher[char]
            else:
                encrypted_message += char

        print("Encrypted message:", encrypted_message)

# If user selects Caesar...

    if encrypt.lower() == "caesar":
        while True:
            key = input("Please enter the shift value: ")
            if key.isdigit():
                key = int(key)
                break
            else:
                print("Invalid input. Please enter a valid integer.")

        message = input("Please enter the message to encrypt in Caesar: ")
        encrypted_message = ""

        for char in message:
            if char.isalpha():
                shift = key % 26
                if char.isupper():
                    encrypted_message += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                else:
                    encrypted_message += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            else:
                encrypted_message += char

        print("Encrypted message:", encrypted_message)

# Decryption lines
if choice.lower() == "decrypt":
    decrypt = input(
        "Choose your cipher you want to decrypt. The avaliable options are Caesar and Qwerty. Please enter your choice: ")

# This is a cryptography project written in Python, where the user can try using the Caesar Cipher to encrypt and decrypt their message.
# Credit is given to an AI Debugger that was part of my course toolkit for assistance with debugging and planning out this code. Some writing assistance was given as well, however, I have wrote the majority of this code.

# Lists of the Alphabet to be used in the procedures
uppercase_alphabets = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
]
lowercase_alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]

# Encrypt Caesar Procedure

def encrypt_caesar(key, message):
    encrypted_message = ""
    for char in message:
        if char.isalpha():
            shift = key % 26
            if char.isupper():
                # I learned about the ord() function from the AI Debugger
                encrypted_message += uppercase_alphabets[(ord(char) - ord('A') + shift) % 26]
            else:
                # I learned about the ord() function from the AI Debugger
                encrypted_message += lowercase_alphabets[(ord(char) - ord('a') + shift) % 26]
        else:
            encrypted_message += char
    return encrypted_message

# Decrypt Caesar Procedure

def decrypt_caesar(key, message):
    decrypted_message = ""
    for char in message:
        if char.isalpha():
            shift = key % 26
            if char.isupper():
                # I learned about the ord() function from the AI Debugger
                decrypted_message += uppercase_alphabets[(ord(char) - ord('A') - shift) % 26]
            else:
                # I learned about the ord() function from the AI Debugger
                decrypted_message += lowercase_alphabets[(ord(char) - ord('a') - shift) % 26]
        else:
            decrypted_message += char
    return decrypted_message

## MAIN CODE ##

while True:
    choice = input(
        "The intent of this project is to encrypt and decrypt messages using the Caesar Cipher.\nDo you wish to encrypt or decrypt your message? ")
    if choice.lower() == "encrypt" or choice.lower() == "decrypt":
        break

# Caesar Code Encryption (with encrypt_caesar function defined above)
if choice.lower() == "encrypt":
    while True:
        key = input("Please enter the shift value: ")
        if key.isdigit():
            key = int(key)
            break
        else:
            print("Invalid input. Please enter a valid integer.")

    message = input("Please enter the message to encrypt in Caesar: ")
    encrypted_message = encrypt_caesar(key, message)
    print("Here is the encrypted message:", encrypted_message)

# Caesar Code Decryption (with decrypt_caesar function defined above)
elif choice.lower() == "decrypt":
    while True:
        key = input("Please enter the shift value: ")
        if key.isdigit():
            key = int(key)
            break
        else:
            print("Invalid input. Please enter a valid integer.")

    message = input("Please enter the message to decrypt in Caesar: ")
    decrypted_message = decrypt_caesar(key, message)
    print("Here is the decrypted message:", decrypted_message)



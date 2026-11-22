# This is a cryptography project written in Python, where the user can try various types of cryptography to encrypt and decrypt their message.
# Credits are given to the CS50 Duck Debugger for partial help with debugging and planning out this code. Some writing assistance was given as well.


qwerty_cipher = {
    'a': 'q', 'b': 'w', 'c': 'e', 'd': 'r', 'e': 't', 'f': 'y', 'g': 'u', 'h': 'i', 'i': 'o', 'j': 'p',
    'k': 'a', 'l': 's', 'm': 'd', 'n': 'f', 'o': 'g', 'p': 'h', 'q': 'j', 'r': 'k', 's': 'l', 't': 'z',
    'u': 'x', 'v': 'c', 'w': 'v', 'x': 'b', 'y': 'n', 'z': 'm'
}

atbash_cipher = {
    'a': 'z', 'b': 'y', 'c': 'x', 'd': 'w', 'e': 'v', 'f': 'u', 'g': 't', 'h': 's', 'i': 'r', 'j': 'q',
    'k': 'p', 'l': 'o', 'm': 'n', 'n': 'm', 'o': 'l', 'p': 'k', 'q': 'j', 'r': 'i', 's': 'h', 't': 'g',
    'u': 'f', 'v': 'e', 'w': 'd', 'x': 'c', 'y': 'b', 'z': 'a'
}

def encrypt_none(choice):
    if choice.lower() in ["caesar", "atbash", "qwerty"]:
        return choice.lower()
    else:
        print("Invalid choice. Please try again.")
        return None


def encrypt_qwerty(choice):
    if choice.lower() == "qwerty":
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


def encrypt_caesar(choice):
    if choice.lower() == "caesar":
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


def encrypt_atbash(choice):
    if choice.lower() == "atbash":
        message = input("Please enter the message to encrypt in Atbash: ")
        encrypted_message = ""

        for char in message:
            if char.isalpha():
                if char.isupper():
                    encrypted_message += atbash_cipher[char.lower()].upper()
                else:
                    encrypted_message += atbash_cipher[char]
            else:
                encrypted_message += char

        print("Encrypted message:", encrypted_message)


# Main Program: This is excellent, because I can use these functions anywhere now, since I already defined them.
while True:
    try:
        encrypt = input("Choose your cipher for encryption. The available options are Caesar, Atbash and Qwerty. Please enter your choice: ")
    except OSError:
        print("Invalid Input. Please provide a choice provided.")
        encrypt = None

if encrypt.lower is not None:
    if encrypt.lower == "qwerty":
        encrypt_qwerty(encrypt)
    elif encrypt.lower == "caesar":
        encrypt_caesar(encrypt)
    elif encrypt.lower == "atbash":
        encrypt_atbash(encrypt)
    else:
        print("Invalid choice.")

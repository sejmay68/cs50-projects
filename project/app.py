# This is a cryptography project written in Python, where the user can try various types of cryptography to encrypt and decrypt their message.
# Credits are given to the CS50 Duck Debugger for partial help with debugging and planning out this code. Some writing assistance was given as well.

from flask import Flask, request, render_template

app = Flask(__name__)

qwerty_cipher = {
    'a': 'q', 'b': 'w', 'c': 'e', 'd': 'r', 'e': 't', 'f': 'y', 'g': 'u', 'h': 'i', 'i': 'o', 'j': 'p',
    'k': 'a', 'l': 's', 'm': 'd', 'n': 'f', 'o': 'g', 'p': 'h', 'q': 'j', 'r': 'k', 's': 'l', 't': 'z',
    'u': 'x', 'v': 'c', 'w': 'v', 'x': 'b', 'y': 'n', 'z': 'm'
}

reverse_qwerty_cipher = {v: k for k, v in qwerty_cipher.items()}

def atbash_cipher(text):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    reversed_alphabet = alphabet[::-1]
    cipher = str.maketrans(alphabet + alphabet.upper(), reversed_alphabet + reversed_alphabet.upper())
    return text.translate(cipher)

def vigenere_cipher(text, key, decrypt=False):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    key = key.lower()
    key_indices = [alphabet.index(k) for k in key]
    result = []
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = key_indices[key_index % len(key)]
            if decrypt:
                shift = -shift
            if char.isupper():
                result.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
            else:
                result.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
            key_index += 1
        else:
            result.append(char)

    return ''.join(result)

@app.route("/")
def index():
    return render_template("crypto.html")

@app.route("/encrypt", methods=["POST"])
def encrypt():
    try:
        cipher = request.form.get("cipher")
        message = request.form.get("message")
        key = request.form.get("key")
        encrypted_message = ""

        if cipher == "qwerty":
            for char in message:
                if char.isalpha():
                    if char.isupper():
                        encrypted_message += qwerty_cipher[char.lower()].upper()
                    else:
                        encrypted_message += qwerty_cipher[char]
                else:
                    encrypted_message += char

        elif cipher == "caesar":
            shift = int(key) % 26
            for char in message:
                if char.isalpha():
                    if char.isupper():
                        encrypted_message += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                    else:
                        encrypted_message += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
                else:
                    encrypted_message += char

        elif cipher == "atbash":
            encrypted_message = atbash_cipher(message)

        elif cipher == "vigenere":
            encrypted_message = vigenere_cipher(message, key)

        return render_template("crypted.html", message=encrypted_message)
    except Exception as e:
        return str(e)

@app.route("/decrypt", methods=["POST"])
def decrypt():
    try:
        cipher = request.form.get("cipher")
        message = request.form.get("message")
        key = request.form.get("key")
        decrypted_message = ""

        if cipher == "qwerty":
            for char in message:
                if char.isalpha():
                    if char.isupper():
                        decrypted_message += reverse_qwerty_cipher[char.lower()].upper()
                    else:
                        decrypted_message += reverse_qwerty_cipher[char]
                else:
                    decrypted_message += char

        elif cipher == "caesar":
            shift = int(key) % 26
            for char in message:
                if char.isalpha():
                    if char.isupper():
                        decrypted_message += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
                    else:
                        decrypted_message += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
                else:
                    decrypted_message += char

        elif cipher == "atbash":
            decrypted_message = atbash_cipher(message)

        elif cipher == "vigenere":
            decrypted_message = vigenere_cipher(message, key, decrypt=True)

        return render_template("crypted.html", message=decrypted_message)
    except Exception as e:
        return str(e)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)

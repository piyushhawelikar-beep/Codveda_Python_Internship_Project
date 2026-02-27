def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

if __name__ == "__main__":
    text = input("Enter text: ")
    shift = 3
    encrypted = encrypt(text, shift)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypt(encrypted, shift))

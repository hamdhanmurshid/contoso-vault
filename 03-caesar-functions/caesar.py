def shift_char(character: str, key: int) -> str:
    shifted_character: str = character

    if "A" <= character <= "Z":
        shifted: int = ord(character) + key

        if shifted > ord("Z"):
            shifted -= 26

        if shifted < ord("A"):
            shifted += 26

        shifted_character = chr(shifted)

    elif "a" <= character <= "z":
        shifted: int = ord(character) + key

        if shifted > ord("z"):
            shifted -= 26

        if shifted < ord("a"):
            shifted += 26

        shifted_character = chr(shifted)

    return shifted_character


def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""

    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    plaintext: str = encrypt(ciphertext, -key)

    return plaintext


message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print("Ciphertext: " + ciphertext)

plaintext: str = decrypt(ciphertext, key)
print("Plaintext: " + plaintext)

assert plaintext == message
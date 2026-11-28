# output: "print"
# input: "input" (default: string)

message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = ""

#Encryt
for letter in message:
    if letter >= "A" and letter <= "Z":
        ciphertext_letter: int = ord(letter) + key

        if ciphertext_letter > ord("Z"):
            ciphertext_letter -= 26

        ciphertext += chr(ciphertext_letter)

    elif letter >= "a" and letter <= "z":
        ciphertext_letter: int = ord(letter) + key

        if ciphertext_letter > ord("z"):
            ciphertext_letter -= 26

        ciphertext += chr(ciphertext_letter)

    else:
        ciphertext += letter

print("Ciphertext: " + ciphertext)

plaintext: str = ""

#Decrypt
for letter in ciphertext:
    if letter >= "A" and letter <= "Z":
        plaintext_letter: int = ord(letter) - key

        if plaintext_letter < ord("A"):
            plaintext_letter += 26

        plaintext += chr(plaintext_letter)

    elif letter >= "a" and letter <= "z":
        plaintext_letter: int = ord(letter) - key

        if plaintext_letter < ord("a"):
            plaintext_letter += 26

        plaintext += chr(plaintext_letter)

    else:
        plaintext += letter

print("Plaintext: " + plaintext)

#checks
assert plaintext == message
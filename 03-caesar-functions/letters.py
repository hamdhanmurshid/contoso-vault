def count_letters(message: str) -> int:
    count: int = 0

    for character in message:
        if "A" <= character <= "Z":
            count += 1

        elif "a" <= character <= "z":
            count += 1

    return count


message: str = input("Message: ")

print("Letters: " + str(count_letters(message)))
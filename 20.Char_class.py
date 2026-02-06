s = input("Enter a string: ")
char_count = {
    "alphabets": 0,
    "digits": 0,
    "special_characters": 0
}
for ch in s:
    if ch.isalpha():
        char_count["alphabets"] += 1
    elif ch.isdigit():
        char_count["digits"] += 1
    else:
        char_count["special_characters"] += 1

print(char_count)

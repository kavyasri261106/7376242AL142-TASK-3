words = input("Enter words separated by space: ").split()
grouped = {}
for word in words:
    length = len(word)
    if length in grouped:
        grouped[length].append(word)
    else:
        grouped[length] = [word]

print("Words grouped by length:", grouped)

sentence = input("Enter a sentence: ").split()
co_occurrence = {}
for i in range(len(sentence) - 1):
    pair = (sentence[i], sentence[i + 1])
    if pair in co_occurrence:
        co_occurrence[pair] += 1
    else:
        co_occurrence[pair] = 1
print("Word co-occurrence count:", co_occurrence)

n = int(input("Enter number of sentences: "))
unique_words = set()
for _ in range(n):
    sentence = input("Enter sentence: ")
    words = sentence.split()
    for word in words:
        unique_words.add(word.lower())  # convert to lowercase to avoid duplicates like 'The' and 'the'

print("Unique words across all sentences:", unique_words)

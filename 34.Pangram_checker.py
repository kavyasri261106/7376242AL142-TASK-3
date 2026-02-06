import string
sentence = input("Enter a sentence: ").lower()
alphabets = set(string.ascii_lowercase)
sentence_letters = set(filter(str.isalpha, sentence))
if alphabets <= sentence_letters:
    print("The sentence is a pangram.")
else:
    print("The sentence is not a pangram.")

expected_vocab = set(input("Enter expected vocabulary words separated by space: ").split())
n = int(input("Enter number of documents: "))
documents = []
for i in range(n):
    doc_words = input(f"Enter words for document {i+1} separated by space: ").split()
    documents.extend(doc_words)
documents_set = set(word.lower() for word in documents)
expected_vocab_lower = set(word.lower() for word in expected_vocab)

covered_words = expected_vocab_lower & documents_set
missing_words = expected_vocab_lower - documents_set
coverage_percentage = (len(covered_words) / len(expected_vocab_lower)) * 100

print(f"\nVocabulary Coverage: {coverage_percentage:.2f}%")
print("Missing Words:", missing_words)

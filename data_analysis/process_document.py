import string
from collections import Counter

documents = [
    {
        "id": 1,
        "text": "  Python is GREAT! Python is easy to learn.  ",
        "category": "tech",
    },
    {"id": 2, "text": "AI is powerful. AI can change the world!", "category": "tech"},
    {"id": 3, "text": "  The weather is good today. ", "category": "life"},
]


def clean_text(text):
    normalized = text.strip().lower()
    cleaned = "".join(char for char in normalized if char not in string.punctuation)
    return cleaned


def tokenize(text):
    return text.split()


def process_documents(documents):
    results = []
    for document in documents:
        words = tokenize(clean_text(document["text"]))

        results.append(
            {
                "id": document["id"],
                "words": words,
                "word_count": len(words),
            }
        )
    return results


def count_words(documents):
    total_words = [word for document in documents for word in document["words"]]
    return Counter(total_words)


def get_top_words(words, n=2):
    return words.most_common(n)


def main():
    processed = process_documents(documents)
    counted = count_words(processed)
    top_words = get_top_words(counted)
    print(dict(counted))
    print(top_words)


main()

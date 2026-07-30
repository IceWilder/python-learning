def count_words(words):
    counts = {}
    for word in words:
        if word not in counts:
            counts[word] = 0
        counts[word] += 1
    return counts


words = ["python", "java", "python", "go", "python", "go"]
print(count_words(words))

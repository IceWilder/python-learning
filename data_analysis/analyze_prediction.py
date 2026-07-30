results = [
    ("cat", 0.92),
    ("dog", 0.85),
    ("cat", 0.88),
    ("bird", 0.70),
    ("dog", 0.91),
    ("cat", 0.95),
]


def analyze_prediction(results):
    total = {}
    count = {}
    highest = {}
    average = {}
    for name, value in results:
        if name not in count:
            count[name] = 0
            total[name] = 0
            highest[name] = value
        count[name] += 1
        total[name] += value
        highest[name] = max(highest[name], value)
    for name in total:
        average[name] = total[name] / count[name]
    return {
        "count": count,
        "average_confidence": average,
        "highest": highest,
    }


print(analyze_prediction(results))

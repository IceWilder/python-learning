students = [
    ("张三", 80),
    ("李四", 90),
    ("王五", 70),
    ("赵六", 90),
    ("孙七", 60)
]
def analyze_scores(students):
    results = {}
    total = 0
    all_scores = [score for _, score in students]
    score_count = {}
    for _, score in students:
        total = total + score
        if score in score_count :
            score_count[score] = score_count[score] + 1
        else:
            score_count[score] = 1
    results['score_count'] = score_count   
    results['average'] = total / len(students)
    results['max'] = max(all_scores)
    results['min'] = min(all_scores)
    return results
print(analyze_scores(students))
def find_str_nums(text, char):
    return {"length": len(text), "count": text.count(char), "unique": len(set(text))}


result = find_str_nums("hello", "l")

print(result["count"])

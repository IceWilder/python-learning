logs = [
    "ERROR database failed",
    "INFO user login",
    "WARNING disk almost full",
    "ERROR network timeout",
    "INFO logout",
    "ERROR database failed"
]
def analyze_logs(logs):
    result = {}
    for log in logs:
        s = log.split()[0]
        if s in result:
            result[s] = result[s] + 1
        else:
            result[s] = 1            
    return result
print(analyze_logs(logs))

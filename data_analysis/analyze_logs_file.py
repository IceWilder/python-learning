fpath = "/Users/zhangpenghao/Downloads/logs.txt"


def analyze_logs_file(path):
    levels = {}
    events = {}
    error_events = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if not parts:
                continue
            level = parts[2]
            event = parts[3]
            if level not in levels:
                levels[level] = 0
            if event not in events:
                events[event] = 0
            levels[level] += 1
            events[event] += 1
            if level == "ERROR":
                error_events.append(event)
    return {"level_count": levels, "event_count": events, "error_events": error_events}


print(analyze_logs_file(fpath))

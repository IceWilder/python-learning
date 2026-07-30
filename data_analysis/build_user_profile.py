from collections import defaultdict

events = [
    {"user_id": 101, "action": "click", "duration": 3.5, "device": "mobile"},
    {"user_id": 102, "action": "purchase", "duration": 15, "device": "pc"},
    {"user_id": 101, "action": "click", "duration": 2, "device": "mobile"},
    {"user_id": 103, "action": "logout", "duration": 1, "device": "mobile"},
    {"user_id": 102, "action": "purchase", "duration": 20, "device": "pc"},
]


def clean_events(events):
    return [event for event in events if event["duration"] >= 2]


def transform_events(events):
    return [(event["user_id"], event["action"]) for event in events]


def aggregate_users(events):
    groups = defaultdict(lambda: defaultdict(int))
    for user_id, action in events:
        groups[user_id][action] += 1
    return {user_id: dict(actions) for user_id, actions in groups.items()}


def build_user_profile(groups):
    profiles = []

    for user_id, actions in groups.items():
        favorite_action = max(actions, key=actions.get)

        total_events = sum(actions.values())

        profiles.append(
            {
                "user_id": user_id,
                "total_events": total_events,
                "favorite_action": favorite_action,
            }
        )

    return profiles


def main():
    cleaned = clean_events(events)
    transformed = transform_events(cleaned)
    aggregated = aggregate_users(transformed)
    profiles = build_user_profile(aggregated)
    print(profiles)


main()

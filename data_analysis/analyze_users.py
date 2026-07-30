users = [
    {"name": "Alice", "age": 25, "orders": 3, "amount": 120},
    {"name": "Bob", "age": 30, "orders": 5, "amount": 300},
    {"name": "Charlie", "age": 22, "orders": 1, "amount": 50},
    {"name": "David", "age": 35, "orders": 8, "amount": 600},
]


def analyze_users(users):
    total_amount = sum(user["amount"] for user in users)

    top_user = max(users, key=lambda user: user["amount"])["name"]

    return {
        "total_users": len(users),
        "total_amount": total_amount,
        "average_amount": total_amount / len(users),
        "top_user": top_user,
    }


print(analyze_users(users))

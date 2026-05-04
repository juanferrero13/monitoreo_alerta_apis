from typing import List, Dict, Any


def calculate_metrics(user_list: List[Dict]) -> Dict[str, Any]:
    if not isinstance(user_list, list):
        raise TypeError("user_list debe ser una lista")

    total_users = len(user_list)

    total_posts = sum(
        user.get("post_count", 0) for user in user_list if isinstance(user, dict)
    )

    average_posts = total_posts / total_users if total_users > 0 else 0

    most_active = (
        max(user_list, key=lambda u: u.get("post_count", 0)) if user_list else None
    )

    inactive_users = [
        u for u in user_list if isinstance(u, dict) and u.get("post_count", 0) == 0
    ]

    return {
        "total_users": total_users,
        "average_posts": average_posts,
        "most_active": most_active,
        "inactive_users": inactive_users,
    }

import logging
from typing import List, Dict


def classify_activity(post_count: int) -> str:
    if post_count == 0:
        return "inactive"
    if post_count <= 5:
        return "low"
    if post_count <= 10:
        return "medium"
    return "high"


def build_user_list(users: List[Dict], posts: List[Dict]) -> List[Dict]:
    contador: Dict[int, int] = {}

    # contar posts por userId
    for post in posts:
        if not isinstance(post, dict):
            logging.warning("Post inválido ignorado: %s", post)
            continue

        user_id = post.get("userId")
        if not isinstance(user_id, int):
            logging.warning("Post sin userId válido: %s", post)
            continue

        contador[user_id] = contador.get(user_id, 0) + 1

    user_list = []

    for user in users:
        if not isinstance(user, dict):
            logging.warning("User inválido ignorado: %s", user)
            continue

        user_id = user.get("id")
        if not isinstance(user_id, int):
            logging.warning("User sin id válido: %s", user)
            continue

        pc = contador.get(user_id, 0)

        user_list.append(
            {
                "user_id": user_id,
                "name": user.get("name"),
                "email": user.get("email"),
                "post_count": pc,
                "activity_level": classify_activity(pc),
            }
        )

    return user_list

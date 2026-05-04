from typing import Tuple, List, Dict
from api_client import fetch_data
from config import USERS_URL, POSTS_URL


def fetch_all_data() -> Tuple[List[Dict], List[Dict]]:
    users = fetch_data(USERS_URL)
    posts = fetch_data(POSTS_URL)

    if users is None or posts is None:
        raise ValueError("fetch_data devolvió None")

    return users, posts

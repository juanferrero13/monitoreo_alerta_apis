import os
from dotenv import load_dotenv

load_dotenv()

USERS_URL = os.getenv("USERS_URL")
POSTS_URL = os.getenv("POSTS_URL")
if USERS_URL is None or POSTS_URL is None:
    raise ValueError("Faltan variables en el .env")
TIMEOUT: int = int(os.getenv("TIMEOUT", 5))
MAX_RETRIES: int = int(os.getenv("MAX_RETRIES", 3))

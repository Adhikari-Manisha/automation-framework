import requests
from core.config import API_BASE_URL
from core.logger import get_logger

logger = get_logger("APIClient")

def get_users():
    url = f"{API_BASE_URL}/users"
    logger.info(f"GET {url}")
    resp = requests.get(url, timeout=10)
    return resp

def post_post(title: str, body: str, user_id: int = 1):
    url = f"{API_BASE_URL}/posts"
    payload = {"title": title, "body": body, "userId": user_id}
    logger.info(f"POST {url} payload={payload}")
    resp = requests.post(url, json=payload, timeout=10)
    return resp

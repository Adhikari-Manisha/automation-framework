
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "0"))
EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "10"))
RETRY_ATTEMPTS = int(os.getenv("RETRY_ATTEMPTS", "3"))
RETRY_SLEEP = float(os.getenv("RETRY_SLEEP", "0.5"))

SCREENSHOT_DIR = os.getenv("SCREENSHOT_DIR", "screenshots")
LOG_DIR = os.getenv("LOG_DIR", "logs")

SQLITE_DB_PATH = os.path.join(BASE_DIR, "..", "database", "users.db")
SQLITE_DB_PATH = os.path.abspath(SQLITE_DB_PATH)
API_BASE_URL = "https://jsonplaceholder.typicode.com"
SQLITE_DB_PATH = "automation_framework/database/test.db"
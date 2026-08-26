import os

from dotenv import load_dotenv


load_dotenv()


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./roadmap.db"
)

APP_NAME = os.getenv(
    "APP_NAME",
    "Learning Roadmap API"
)

APP_VERSION = os.getenv(
    "APP_VERSION",
    "1.0.0"
)
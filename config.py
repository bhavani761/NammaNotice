
import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "nammanotice-development-secret-key"
    )

    DATABASE_URL = os.getenv("DATABASE_URL")

    if DATABASE_URL:
        # PostgreSQL deployment support
        if DATABASE_URL.startswith("postgres://"):
            DATABASE_URL = DATABASE_URL.replace(
                "postgres://",
                "postgresql://",
                1
            )

        SQLALCHEMY_DATABASE_URI = DATABASE_URL

    else:
        # Local SQLite database
        DATABASE_PATH = os.path.join(
            BASE_DIR,
            "database",
            "nammanotice.db"
        )

        os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

        SQLALCHEMY_DATABASE_URI = (
            "sqlite:///" + DATABASE_PATH.replace("\\", "/")
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

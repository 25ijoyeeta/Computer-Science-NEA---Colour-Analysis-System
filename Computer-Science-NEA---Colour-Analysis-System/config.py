import os

class Config:

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-key-change-me")

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "postgresql://postgres:password@localhost/colour_database"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

# config.py
import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "FYYUR_DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/fyyur"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-prod")

def get_config():
    return Config
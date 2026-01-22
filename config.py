import os
from dotenv import load_dotenv
from utils.exceptions import IncorrectDotEnvFile

dotenv_loaded = load_dotenv(".env.dev")
if not dotenv_loaded:
    raise IncorrectDotEnvFile("Attempt to load a non-existent environment variables file! Please update the settings in config.py.")

class Settings:
    DEBUG=True

    class WebApp:
        SECRET_KEY = os.getenv("SECRET_KEY")

    class JWT:
        JWT_KEY = os.getenv("JWT_KEY")
        JWT_LIFETIME = os.getenv("JWT_LIFETIME")

    class Alchemy:
        POOL_SIZE = 10
        MAX_OVERFLOW = 10

    class Database:
        DB_USER = os.getenv("DB_USER")
        DB_PASSWORD = os.getenv("DB_PASSWORD")
        DB_HOST = os.getenv("DB_HOST")
        DB_NAME = os.getenv("DB_NAME")
        DB_PORT = os.getenv("DB_PORT")



import os
from dotenv import load_dotenv

load_dotenv()  #loads variables from .env file

class Settings:
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:root@localhost:5432/ambulance_agent"
    )
settings = Settings()
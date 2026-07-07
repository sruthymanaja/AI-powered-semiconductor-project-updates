import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    app_name = os.getenv("APP_NAME", "Project AI Agent")
    app_version = os.getenv("APP_VERSION", "1.0.0")

    debug = os.getenv("DEBUG", "True") == "True"

    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", 8000))

    database_url = os.getenv("DATABASE_URL")

    google_api_key = os.getenv("GOOGLE_API_KEY")

    tavily_api_key = os.getenv("TAVILY_API_KEY")


settings = Settings()
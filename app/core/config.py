import os

class Settings:
    PROJECT_NAME: str = "Department & Employee Management"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./sql_app.db")

settings = Settings()
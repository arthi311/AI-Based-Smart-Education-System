import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "120"))
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./smart_education.db")
    DATASET_PATH: str = os.getenv("DATASET_PATH", "./data/kaggle_qa_sample.csv")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")


settings = Settings()

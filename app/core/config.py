from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Wyszukiwarka Zajęć Sportowo-Rekreacyjnych"
    database_url: str = "sqlite:///./sports_finder.db"
    debug: bool = True

    class Config:
        env_file = ".env"


settings = Settings()

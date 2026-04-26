from dotenv import load_dotenv
from pydantic_settings import BaseSettings

# Load environment variables from .env file
load_dotenv()

# Class Config to hold application configuration settings
class Config(BaseSettings):
    app_name : str = "ScalableFastAPIProject"
    debug : bool = False
    db_user: str = ""
    db_password: str = ""
    db_name : str = "test.db"

    @property
    def database_url(self) -> str:
        return f"sqlite:///{self.db_name}"
    
# Create an instance of Config to be used throughout the application
config = Config()
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    # Google API Key
    google_api_key: str = os.getenv("GOOGLE_API_KEY", "")
    
    # Prefer DATABASE_URL if provided, else build it from components
    database_url: str = os.getenv("DATABASE_URL", "").strip()

    db_dialect: str = os.getenv("DB_DIALECT", "mysql+pymysql")
    db_host: str = os.getenv("DB_HOST", "localhost")
    db_port: str = os.getenv("DB_PORT", "3306")

    db_name: str = os.getenv("MYSQL_DB", "")
    db_user: str = os.getenv("MYSQL_USER", "")
    db_password: str = os.getenv("MYSQL_PASSWORD", "")

    max_rows: int = int(os.getenv("MAX_ROWS", "200"))

    def resolved_database_url(self) -> str:
        if self.database_url:
            return self.database_url
        if not (self.db_name and self.db_user and self.db_password):
            raise RuntimeError("Missing MYSQL_DB/MYSQL_USER/MYSQL_PASSWORD in .env")
        return f"{self.db_dialect}://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"

settings = Settings()

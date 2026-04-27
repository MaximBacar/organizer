from app.config import settings
from app.database.database import Database
from app.database.sqlite import SQLiteDatabase
from app.database.postgres import PostgresDatabase

def create_database() -> Database:
    url : str = settings.database_url

    if url.startswith("sqlite"):
        return SQLiteDatabase(url)
    elif url.startswith("postgresql"):
        return PostgresDatabase(url)
    
    raise ValueError(f"Unsupported database URL: {url}")
from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from app.database.database import Database

class SQLiteDatabase(Database):

    def __init__(self, url: str):
        self.url = url
        self.engine = self.build_engine()
        self.apply_connection_events()
        self.session_factory = self.build_session_factory()

    def build_engine(self) -> AsyncEngine:
        return create_async_engine(
            self.url,
            connect_args={"check_same_thread": False},
        )

    def apply_connection_events(self) -> None:
        @event.listens_for(self.engine.sync_engine, "connect")
        def set_pragmas(conn, _):
            conn.execute("PRAGMA foreign_keys=ON")
            conn.execute("PRAGMA journal_mode=WAL")
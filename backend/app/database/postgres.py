from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from app.database.database import Database

class PostgresDatabase(Database):

    def __init__(self, url: str):
        self.url = url
        self.engine = self.build_engine()
        self.apply_connection_events()
        self.session_factory = self.build_session_factory()

    def build_engine(self) -> AsyncEngine:
        return create_async_engine(
            self.url,
            pool_size=10,
            max_overflow=20,
            pool_pre_ping=True,
        )

    def apply_connection_events(self) -> None:
        # @event.listens_for(self.engine.sync_engine, "connect")
        # def register_pgvector(conn, _):
        #     register_vector(conn)
        pass
from abc import ABC, abstractmethod
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker

class Database(ABC):

    engine: AsyncEngine
    session_factory: async_sessionmaker

    @abstractmethod
    def build_engine(self) -> AsyncEngine: ...

    @abstractmethod
    def apply_connection_events(self) -> None: ...

    def build_session_factory(self) -> async_sessionmaker:
        return async_sessionmaker(self.engine, expire_on_commit=False)

    async def get_session(self):
        async with self.session_factory() as session:
            yield session

    async def dispose(self) -> None:
        await self.engine.dispose()
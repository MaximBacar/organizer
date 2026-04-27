from fastapi import Request, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.database import Database

def get_db(request: Request) -> Database:
    return request.app.state.db

async def get_session(db: Database = Depends(get_db)) -> AsyncSession:
    async with db.session_factory() as session:
        yield session
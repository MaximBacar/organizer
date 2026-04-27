from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.factory import create_database

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db = create_database()
    yield
    await app.state.db.dispose()
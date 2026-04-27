from fastapi import FastAPI
from app.lifespan import lifespan
from app.mailbox.router import router as mailbox_router

app = FastAPI(lifespan=lifespan)
app.include_router(mailbox_router)
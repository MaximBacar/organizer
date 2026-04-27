from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies import get_session
from app.mailbox import service
from app.mailbox.schemas import MailboxCreate, MailboxUpdate, MailboxRead
from app.mailbox.models import Mailbox
import uuid

router = APIRouter(prefix="/mailboxes", tags=["email"])

async def get_mailbox_or_404(
    mailbox_id: uuid.UUID,
    db: AsyncSession = Depends(get_session),
) -> Mailbox:
    mailbox = await service.get_mailbox(db, mailbox_id)
    if not mailbox:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mailbox not found")
    return mailbox

@router.get("/", response_model=list[MailboxRead])
async def list_mailboxes(db: AsyncSession = Depends(get_session)):
    return await service.get_all_mailboxes(db)

@router.get("/{mailbox_id}", response_model=MailboxRead)
async def get_mailbox(mailbox=Depends(get_mailbox_or_404)):
    return mailbox

@router.post("/", response_model=MailboxRead, status_code=status.HTTP_201_CREATED)
async def create_mailbox(data: MailboxCreate, db: AsyncSession = Depends(get_session)):
    existing = await service.get_mailbox_by_uid(db, data.uid)
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Mailbox already exists")
    return await service.create_mailbox(db, data)

@router.patch("/{mailbox_id}", response_model=MailboxRead)
async def update_mailbox(
    data: MailboxUpdate,
    mailbox=Depends(get_mailbox_or_404),
    db: AsyncSession = Depends(get_session),
):
    return await service.update_mailbox(db, mailbox, data)

@router.delete("/{mailbox_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_mailbox(
    mailbox=Depends(get_mailbox_or_404),
    db: AsyncSession = Depends(get_session),
):
    await service.delete_mailbox(db, mailbox)
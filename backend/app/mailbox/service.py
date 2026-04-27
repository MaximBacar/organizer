from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.mailbox.models import Mailbox
from app.mailbox.schemas import MailboxCreate, MailboxUpdate
import uuid

async def get_mailbox(db: AsyncSession, mailbox_id: uuid.UUID) -> Mailbox | None:
    result = await db.execute(select(Mailbox).where(Mailbox.id == mailbox_id))
    return result.scalar_one_or_none()

async def get_mailbox_by_uid(db: AsyncSession, uid: str) -> Mailbox | None:
    result = await db.execute(select(Mailbox).where(Mailbox.uid == uid))
    return result.scalar_one_or_none()

async def get_all_mailboxes(db: AsyncSession) -> list[Mailbox]:
    result = await db.execute(select(Mailbox))
    return list(result.scalars().all())

async def create_mailbox(db: AsyncSession, data: MailboxCreate) -> Mailbox:
    mailbox = Mailbox(**data.model_dump())
    db.add(mailbox)
    await db.commit()
    await db.refresh(mailbox)
    return mailbox

async def update_mailbox(db: AsyncSession, mailbox: Mailbox, data: MailboxUpdate) -> Mailbox:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(mailbox, field, value)
    await db.commit()
    await db.refresh(mailbox)
    return mailbox

async def delete_mailbox(db: AsyncSession, mailbox: Mailbox) -> None:
    await db.delete(mailbox)
    await db.commit()
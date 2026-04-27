from pydantic import BaseModel, ConfigDict, EmailStr
from app.mailbox.models import EmailProvider
from datetime import datetime
import uuid


class MailboxCreate(BaseModel):
    provider:      EmailProvider
    uid:           EmailStr
    access_token:  str
    refresh_token: str


class MailboxUpdate(BaseModel):
    access_token:  str
    refresh_token: str


class MailboxRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:         uuid.UUID
    provider:   EmailProvider
    uid:        str
    created_at: datetime
    updated_at: datetime | None


class MailboxList(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    total:     int
    mailboxes: list[MailboxRead]
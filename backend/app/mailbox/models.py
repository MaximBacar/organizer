from enum import StrEnum
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy_utils import UUIDType
from app.database.base import Base, TimestampMixin
import uuid


class EmailProvider(StrEnum):
    GMAIL   = "gmail"
    OUTLOOK = "outlook"
    YAHOO   = "yahoo"


class Mailbox(Base, TimestampMixin):
    __tablename__ = "mailboxes"

    id:            Mapped[uuid.UUID]      = mapped_column(UUIDType, primary_key=True, default=uuid.uuid4)
    provider:      Mapped[EmailProvider]  = mapped_column(String(20))
    uid:           Mapped[str]            = mapped_column(String(255), unique=True, index=True)
    access_token:  Mapped[str]            = mapped_column(String(2048))
    refresh_token: Mapped[str]            = mapped_column(String(2048))
# Purpose: Sets up the formatting of the database

from datetime import datetime, timezone
from sqlalchemy import JSON, Column, Integer, String, DateTime, Text, Enum as SQLEnum
from .database import Base
import enum

class MovieStatus(str, enum.Enum):
        PENDING = "pending"
        AVAILABLE = "available"
        NOTIFIED = "notified"


class Watchlist(Base):
    __tablename__ = "watchlist"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    tmdb_id = Column(Integer, index=True, nullable=False)
    release_year = Column(String, nullable = True)
    status = Column(SQLEnum(MovieStatus), default = MovieStatus.PENDING, index = True)
    streaming_service = Column(JSON,default=list, nullable=True)
    created_at = Column(DateTime, default=lambda:datetime.now(timezone.utc))

class Settings(Base):
    __tablename__ = "settings" 

    id = Column(Integer, primary_key=True, default=1)
    region = Column(String, default="US")
    available_services = Column(JSON, default=list)
    notification_target = Column(String, nullable=True)
    
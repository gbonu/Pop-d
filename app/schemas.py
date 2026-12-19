# Purpose: setting up schemas for the FastAPI endpoints

from datetime import datetime
from typing import Any, Optional, List
from pydantic import BaseModel, ConfigDict
from app.models import MovieStatus

# Input schema: what the user sends to add a movie
class MovieCreate(BaseModel):
    title: str


# Output schema: how the API formats a movie when returning it to the user
class MovieResponse(BaseModel):
    id: int
    title: str
    tmdb_id: int
    release_year: Optional[str] = None
    status: MovieStatus
    streaming_service: Optional[List[Any]] = []
    created_at: Optional[datetime] = None

    # Allows Pydantic to read directly from SQLAlchemy database objects
    model_config = ConfigDict(from_attributes=True)


# Update schema: what the user can change in their settings
class SettingsUpdate(BaseModel):
    region : Optional[str] = "US"
    available_services : Optional[List[str]] = []
    notification_target : Optional[str] = None


# Response schema: the notification the user will get
class SettingsResponse(BaseModel):
    id: int
    region : Optional[str] = "US"
    available_services : Optional[List[str]] = []
    notification_target : Optional[str] = None
    model_config = ConfigDict(from_attributes=True)

# Movie Schema: formatting so movie will be returned with the associated services as well
class Movie(BaseModel):
    title: str
    services: List[Any]

# Summary Schema: immediate check on a searched for movie
class CheckResponse(BaseModel):
    checked: int
    found: int  
    available_movies: List[Movie]



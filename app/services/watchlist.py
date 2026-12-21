# Purpose: searches for the movie and then adds to the database only if it's not already present

from sqlalchemy.orm import Session
from fastapi import HTTPException 
from app.models import Watchlist, MovieStatus
from app.services.checker import find_matching_services
from app.services.tmdb import search_movie


def add_movie_to_watchlist(db: Session, title: str):
    # looks up the movie on TMDB first
    movie = search_movie(title)
    if not movie:
        raise HTTPException(status_code=404, detail=f"Movie '{title}' not found on TMDB")

    # avoids adding the same movie twice
    duplicate = db.query(Watchlist).filter(Watchlist.tmdb_id == movie["tmdb_id"]).first()
    if(duplicate):
        raise HTTPException(
            status_code=400, 
            detail=f"'{duplicate.title}' is already in your watchlist (Status: {duplicate.status.value})!"
        )

    # checks right away if it's already streaming on the user's services
    matched = find_matching_services(db, movie["tmdb_id"])

    new_movie = Watchlist(
        title = movie["title"],
        tmdb_id = movie["tmdb_id"],
        release_year = movie["release_year"],
        status = MovieStatus.AVAILABLE if matched else MovieStatus.PENDING,
        streaming_service = matched
    )

    db.add(new_movie)
    db.commit()
    db.refresh(new_movie)

    return new_movie 


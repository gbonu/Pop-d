from sqlalchemy.orm import Session
from fastapi import HTTPException 
from app.models import Watchlist, MovieStatus
from app.services.tmdb import search_movie


# 1. Accept db: Session and title: str.
#   2. Call search_movie(title). If TMDB finds nothing, raise an error or return None. 
#   3. Check for duplicates: Query SQLite to see if a movie with that tmdb_id already exists. 
#   4. If it already exists, return the existing movie (or notify the caller). 
#   5. If it doesn't exist, create a new Watchlist item, save it with db.add(), db.commit(), db.refresh(),
#   and return it.

def add_movie_to_watchlist(db: Session, title: str):
    movie = search_movie(title)
    if not movie:
        raise HTTPException(status_code=404, detail=f"Movie '{title}' not found on TMDB")

    duplicate = db.query(Watchlist).filter(Watchlist.tmdb_id == movie["tmdb_id"]).first()
    if(duplicate):
        raise HTTPException(
            status_code=400, 
            detail=f"'{duplicate.title}' is already in your watchlist (Status: {duplicate.status.value})!"
        )

    new_movie = Watchlist(
        title = movie["title"],
        tmdb_id = movie["tmdb_id"],
        release_year = movie["release_year"],
        status = MovieStatus.PENDING
    )

    db.add(new_movie)
    db.commit()
    db.refresh(new_movie)

    return new_movie 


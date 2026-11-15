# Purpose: user interaction APIs
 
from typing import List
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
  
from app.database import engine, Base, get_db
from app.models import Watchlist, Settings
from app.schemas import (
    MovieCreate, MovieResponse, 
    SettingsUpdate, SettingsResponse,  
    CheckResponse
)
from app.services.watchlist import add_movie_to_watchlist
from app.services.checker import check_watchlist 


# Create tables in SQLite if they don't already exist 
Base.metadata.create_all(bind=engine)                                                                  
                                                                                                           
app = FastAPI(title="Pop'd API", description="Movie Streaming Availability Tracker")


# POST /movies: adds a movie by title to the database while checking for duplicates 
@app.post("/movies", response_model=MovieResponse, status_code=status.HTTP_201_CREATED)
def add_movie(movie_in: MovieCreate, db: Session = Depends(get_db)):
    return add_movie_to_watchlist(db, movie_in.title)

# GET /movies : returns all of the movies in the watchlist
@app.get("/movies", response_model=List[MovieResponse])
def get_movies(db: Session = Depends(get_db)):
    return db.query(Watchlist).all()

# DELETE /movies/{movie_id} : Remove a movie from your watchlist
@app.delete("movies/{movie_id}")
def delete_movie(id: int, db: Session = Depends(get_db)):
    movie = db.query(Watchlist).filter(Watchlist.id == id).first()
    db.delete(movie)
    db.commit()
    return {"message": f"{movie.title} has been deleted from your watchlist!"}



# POST /check : Runs the availability checker and updates database
@app.post("/check", response_model=CheckResponse)
def check_movies(db: Session = Depends(get_db)):
    return check_watchlist(db)


# GET /settings : View your streaming subscriptions & region
@app.get("/settings", response_model= SettingsUpdate)
def get_settings(db: Session = Depends(get_db)):
    return db.query(Settings).first()


# PUT /settings : Update user settings
@app.put("/settings", response_model=SettingsResponse)
def update_settings(updates: SettingsUpdate, db: Session = Depends(get_db)):
    settings = db.query(Settings).first()
    if updates.region is not None:
        settings.region = updates.region
    if updates.available_services is not None:
        settings.available_services = updates.available_services
    if updates.notification_target is not None:
        settings.notification_target = updates.notification_target

    db.commit()
    db.refresh(settings)
    return settings
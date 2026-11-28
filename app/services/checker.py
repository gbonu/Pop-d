# Purpose: checks which movies in the database are available for streaming and where


from sqlalchemy.orm import Session
from app.models import Watchlist, Settings, MovieStatus
from app.services.tmdb import get_streaming_services
from app.services.notifier import notify


# Checks which movies are available, returns those movies, and simultaneously updates those movies as available in the database 
def check_watchlist(after_setting_update, db: Session):
    settings = db.query(Settings).first()


    region = settings.region if settings else "US"

    #creating a set of the services the user owns for faster cross-check later
    user_streaming_services = settings.available_services if settings and settings.available_services else ["Netflix", "Prime Video", "Max", "Hulu", "Disney Plus"]
    user_services_set = {services.strip().lower() for services in user_streaming_services}

    target = settings.notification_target if settings else None

    # grabs all of the pending movies from the watchlist table
    # if the settings were just updated, a service might've been dropped and a movie
    # that was previously available on that service should be re-represented as unavailable
    if after_setting_update:
        pending_movies = db.query(Watchlist).all()
    else:
        pending_movies = db.query(Watchlist).filter(Watchlist.status == MovieStatus.PENDING).all()
    #returns early if there aren't any pending movies
    if not pending_movies:                                                                                 
        return {"message": "No pending movies to check", "checked": 0, "found": 0, "available_movies": []} 

    #array of movies that have matches
    matches = []
    for movie in pending_movies:
        available_services = get_streaming_services(movie.tmdb_id, region)
        matched = [
            provider for provider in available_services 
            if provider.lower() in user_services_set      
        ]

        #the movie is available on streaming services
        if matched:
            movie.status = MovieStatus.AVAILABLE
            movie.streaming_service = matched

            #letting ther user know that it's been found 
            notify(movie.title, matched, target=target)

            matches.append({
                "title": movie.title,
                "services": matched
            })
        else:
            movie.status = MovieStatus.PENDING
            movie.streaming_service = []

    db.commit()
    return {
        "checked" : len(pending_movies),
        "found" : len(matches),
        "available_movies": matches
    }

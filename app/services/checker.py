# Purpose: checks which movies in the database are available for streaming and where


from sqlalchemy.orm import Session
from app.models import Watchlist, Settings, MovieStatus
from app.services.tmdb import get_streaming_services
from app.services.notifier import notify, batch_notify


DEFAULT_SERVICES = ["Netflix", "Prime Video", "Max", "Hulu", "Disney Plus"]


def _get_checker_settings(db: Session):
    """Fetch user region, normalized subscribed services set, and notification target."""
    settings = db.query(Settings).first()
    region = settings.region if settings and settings.region else "US"
    user_streaming_services = (
        settings.available_services
        if settings and settings.available_services
        else DEFAULT_SERVICES
    )
    user_services_set = {service.strip().lower() for service in user_streaming_services}
    target = settings.notification_target if settings else None
    return region, user_services_set, target


def find_matching_services(
    db: Session,
    tmdb_id: int,
    region: str | None = None,
    user_services_set: set[str] | None = None,
) -> list[dict]:
    """Return user-subscribed streaming services currently carrying the given TMDB movie."""
    if region is None or user_services_set is None:
        default_region, default_services_set, _ = _get_checker_settings(db)
        if region is None:
            region = default_region
        if user_services_set is None:
            user_services_set = default_services_set

    available_services = get_streaming_services(tmdb_id, region)
    return [
        provider for provider in available_services
        if provider["name"].lower() in user_services_set
    ]


# Checks which movies are available, returns those movies, and simultaneously updates those movies as available in the database 
def check_watchlist(after_setting_update, db: Session, send_notification: bool = False):
    region, user_services_set, target = _get_checker_settings(db)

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
        matched = find_matching_services(
            db,
            movie.tmdb_id,
            region=region,
            user_services_set=user_services_set,
        )

        #the movie is available on streaming services
        if matched:
            movie.status = MovieStatus.AVAILABLE
            movie.streaming_service = matched

            matches.append({
                "title": movie.title,
                "services": matched
            })
        else:
            movie.status = MovieStatus.PENDING
            movie.streaming_service = []

    db.commit()
    # only sends the batch email during automated checks when matches are found
    if send_notification and matches:
        batch_notify(matches, target=target)
    return {
        "checked" : len(pending_movies),
        "found" : len(matches),
        "available_movies": matches
    }

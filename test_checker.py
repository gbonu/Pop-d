from app.database import SessionLocal, engine, Base
from app.models import Watchlist, Settings, MovieStatus
from fastapi import HTTPException 
from app.services.tmdb import search_movie
from app.services.checker import check_watchlist
from app.services.watchlist import add_movie_to_watchlist

def test():
    db = SessionLocal()

    try:
        #creating seed data

        movie_1 = search_movie("Fight Club")
        item_1 = Watchlist(
            title = movie_1["title"],
            tmdb_id = movie_1["tmdb_id"],
            release_year = movie_1["release_year"],
            status = MovieStatus.PENDING
        )
        #db.add_movie(item_1)
        add_movie_to_watchlist(db, "fight club")

        movie_2 = search_movie("The Secret Life of Walter Mitty")
        item_2 = Watchlist(
            title = movie_2["title"],
            tmdb_id = movie_2["tmdb_id"],
            release_year = movie_2["release_year"],
            status = MovieStatus.PENDING
        )
        #db.add(item_2)

        add_movie_to_watchlist(db, "the secret life of walter mitty")

        #db.commit()

        print("Initial watchlist added:")
        for m in db.query(Watchlist).all():
            print(f"- {m.title} | Status: {m.status}")

        print("\n--- Running check_watchlist ---")
        # Step 3: Run the checker!
        result = check_watchlist(db) 
        print("Checker Result:", result)
  
        print("\n--- Watchlist after check ---")
        for m in db.query(Watchlist).all():
            print(f"- {m.title} | Status: {m.status} | Services: {m.streaming_service}")
        
    finally:
        db.close()


if __name__ == "__main__":
    try:
        test()
    except HTTPException:
        print("expected")
    
# Purpose: Notifies the user that the movie is available to stream, and where

def notify(movie_title: str, services: list[str], target: str = None):
    print(f"🍿 POP'D ALERT! {movie_title} is now streaming on: {services}!")
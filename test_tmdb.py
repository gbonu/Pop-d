import os
import httpx
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

ACCESS_TOKEN = os.getenv("TMDB_READ_ACCESS_TOKEN")
API_KEY = os.getenv("TMDB_API_KEY")

# TMDB supports both Bearer token auth (v4) and API key (v3) fallback
headers = {
    "accept": "application/json"
}
if ACCESS_TOKEN:
    headers["Authorization"] = f"Bearer {ACCESS_TOKEN}"

def search_movie(title: str):
    """Searches for a movie title and returns the first matching movie's ID."""
    url = "https://api.themoviedb.org/3/search/movie"
    params = {"query": title}
    if not ACCESS_TOKEN and API_KEY:
        params["api_key"] = API_KEY
    
    response = httpx.get(url, headers=headers, params=params)
    response.raise_for_status()
    results = response.json().get("results", [])
    
    if not results:
        print(f"No results found for '{title}'")
        return None
        
    first_movie = results[0]
    print(f"Found: {first_movie['title']} ({first_movie.get('release_date', 'N/A')[:4]}) - ID: {first_movie['id']}")
    return first_movie["id"]

def get_watch_providers(movie_id: int, region: str = "US"):
    """Fetches watch providers (streaming services) for a given movie ID and region."""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}/watch/providers"
    params = {}
    if not ACCESS_TOKEN and API_KEY:
        params["api_key"] = API_KEY
        
    response = httpx.get(url, headers=headers, params=params)
    response.raise_for_status()
    results = response.json().get("results", {})
    
    region_data = results.get(region, {})
    flatrate = region_data.get("flatrate", [])  # "flatrate" = subscription streaming (Netflix, Max, etc.)
    
    print(f"\nStreaming availability in {region}:")
    if flatrate:
        for provider in flatrate:
            print(f"- {provider['provider_name']}")
    else:
        print("Not currently streaming on any subscription service in this region.")

if __name__ == "__main__":
    movie_id = search_movie("Inception")
    if movie_id:
        get_watch_providers(movie_id, region="US")

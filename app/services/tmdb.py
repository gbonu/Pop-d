# Purpose: Sets up the TMDB API functions to search for movies and find what streaming services they're on

import os
import httpx
from dotenv import load_dotenv; load_dotenv()

TMDB_READ_ACCESS_TOKEN = os.getenv("TMDB_READ_ACCESS_TOKEN")
TMDB_API_KEY = os.getenv("TMDB_API_KEY")

headers = {                                                                                          
    "Authorization": f"Bearer {os.getenv('TMDB_READ_ACCESS_TOKEN')}",                                
    "accept": "application/json"                                                                     
}

# searches the movie from the TMDB API and returns internal id, title, and release year
def search_movie(title: str):
    
    response = httpx.get(
        "https://api.themoviedb.org/3/search/movie", 
        headers=headers, 
        params={"query": title}
    )

    #check to see the call worked properly
    response.raise_for_status()

    #converts to python dict
    data = response.json()

    #gets all the results and returns top 
    results = data.get("results", [])
    if not results:
        return None

    top = results[0]
    return {
        "tmdb_id": top["id"],                                                                        
        "title": top["title"],                                                                       
        "release_year": top.get("release_date", "")[:4] or None 
    }
    

def get_streaming_services(tmdb_id: int, region: str = "US"):
    
    response = httpx.get(
        f"https://api.themoviedb.org/3/movie/{tmdb_id}/watch/providers",
        headers=headers
    )
    response.raise_for_status()
    data = response.json()
    results = data.get("results", {})
    region_results = results.get(region, {})
    services = region_results.get("flatrate", [])

    #returns a list of all the providers that are considered to have a flatrate(subscribed to that service)
    return [item["provider_name"] for item in services]






# def search_movie(title: str):
#     """Searches for a movie title and returns the first matching movie's ID."""
#     url = "https://api.themoviedb.org/3/search/movie"
#     params = {"query": title}
#     if not ACCESS_TOKEN and API_KEY:
#         params["api_key"] = API_KEY
    
#     response = httpx.get(url, headers=headers, params=params)
#     response.raise_for_status()
#     results = response.json().get("results", [])
    
#     if not results:
#         print(f"No results found for '{title}'")
#         return None
        
#     first_movie = results[0]
#     print(f"Found: {first_movie['title']} ({first_movie.get('release_date', 'N/A')[:4]}) - ID: {first_movie['id']}")
#     return first_movie["id"]

# Purpose: Sets up the TMDB API functions to search for movies and find what streaming services they're on

import os
import httpx
from dotenv import load_dotenv; load_dotenv()

TMDB_READ_ACCESS_TOKEN = os.getenv("TMDB_READ_ACCESS_TOKEN")
TMDB_API_KEY = os.getenv("TMDB_API_KEY")
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w92" 

# maps TMDB provider names to their websites
SERVICE_URLS = {
        "Netflix": "https://www.netflix.com",                                                                                              
        "Amazon Prime Video": "https://www.amazon.com/gp/video/storefront",                                                                
        "HBO Max": "https://www.max.com",                                                                                                  
        "Hulu": "https://www.hulu.com",                                                                                                    
        "Disney Plus": "https://www.disneyplus.com",                                                                                       
        "Apple TV": "https://tv.apple.com",                                                                                                
        "Paramount Plus": "https://www.paramountplus.com",                                                                                 
} 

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
    # grabs subscription providers (when flatrate) and TMDB's watch link for the region
    region_results = results.get(region, {})
    services = region_results.get("flatrate", [])
    tmdb_watch_link = region_results.get("link")
    
    # bundles provider name, logo url, and link for the frontend
    return[
        {
            "name": item["provider_name"],
            "logo_url": f"{TMDB_IMAGE_BASE}{item['logo_path']}" if item.get("logo_path") else None,
            "link": SERVICE_URLS.get(item["provider_name"], tmdb_watch_link),
        }
        for item in services
    ]
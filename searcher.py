import os
import requests
from dotenv import load_dotenv

load_dotenv()


def search(query):
    """Use SerpAPI to find top contextual links for the reconstructed text."""
    api_key = os.getenv("SERPAPI_KEY")
    if not api_key:
        raise ValueError("SERPAPI_KEY not found. Please set it in a .env file or environment variables.")

    print("Searching web for context...\n")
    params = {
        "engine": "google",
        "q": query,
        "api_key": api_key,
    }
    r = requests.get("https://serpapi.com/search.json", params=params)
    r.raise_for_status()
    data = r.json()

    results = []
    for res in data.get("organic_results", [])[:5]:
        link = res.get("link")
        title = res.get("title")
        snippet = res.get("snippet", "")
        results.append({"title": title, "link": link, "snippet": snippet})
    return results

import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


def search_web(query: str) -> list:
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not found. Please check your .env file.")

    client = TavilyClient(api_key=api_key)

    try:
        response = client.search(query=query, max_results=7)
    except Exception as e:
        raise RuntimeError(f"Tavily search failed: {e}")

    results = []
    for r in response.get("results", []):
        results.append({
            "title": r.get("title", ""),
            "url": r.get("url", ""),
            "content": r.get("content", ""),
        })

    return results

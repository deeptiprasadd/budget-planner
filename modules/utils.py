from duckduckgo_search import DDGS
import random

def get_destination_image(query):
    """
    Fetches a high-quality image URL for a given destination using DuckDuckGo.
    
    Args:
        query (str): The name of the destination or landmark.
        
    Returns:
        str or None: A URL to a large photo if found, otherwise None.
    """
    try:
        # Using the DuckDuckGo Search (DDGS) context manager
        with DDGS() as ddgs:
            # We append 'travel destination' and 'high resolution' to ensure we get 
            # beautiful scenic photos instead of logos or maps.
            search_query = f"{query} travel destination high resolution"
            
            # Requesting large photos only for better UI appearance
            results = ddgs.images(
                keywords=search_query,
                region="wt-wt",
                safesearch="on",
                size="Large",         # Only large images for quality
                type_image="photo",   # Filter for actual photographs
                max_results=5         # Get top 5 candidates
            )
            
            if results:
                # Randomly pick from the top 5 to keep the UI feel fresh and dynamic
                return random.choice(results).get("image")
                
    except Exception as e:
        # Log the error but don't crash the app; the UI will simply show no image
        print(f"Error fetching image for {query}: {e}")
    
    return None


import httpx

def search_web(query: str, max_results: int = 5) -> str:
    """
    DuckDuckGo se search karta hai aur results return karta hai
    """
    
    print(f"\n Searching for: {query}")
    
    url = "https://api.duckduckgo.com/"
    
    params = {
        "q": query,
        "format": "json",
        "kd": "-1",
        "kp": "-2",
        "k1": "-1"
    }
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    try:
        response = httpx.get(url, params=params, headers=headers, timeout=15, follow_redirects=True)
        
        data = response.json()
        
        results = []
        
        # Abstract uthao
        if data.get("Abstract"):
            results.append(f" Summary: {data['Abstract']}")
            
        # AbstractText bhi check karo    
        if data.get("AbstractText"):
            results.append(f" {data['AbstractText']}")

        # Related Topics
        for topic in data.get("RelatedTopics", [])[:max_results]:
            if isinstance(topic, dict) and topic.get("Text"):
                results.append(f"• {topic['Text']}")

        # Answer field
        if data.get("Answer"):
            results.append(f" Answer: {data['Answer']}")

        if not results:
            return "No results found. Try a different query."
        
        return "\n".join(results)
    
    except httpx.TimeoutException:
        return "Error: Request timed out!"
    
    except Exception as e:
        return f"Error occurred: {str(e)}"


if __name__ == "__main__":
    result = search_web("Python programming language")
    print("\n Results:")
    print(result)
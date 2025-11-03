import os
import requests
from dotenv import load_dotenv
load_dotenv()

RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")  # Using the common RAPIDAPI_KEY
TWITTER_BEARER = os.getenv("TWITTER_BEARER_TOKEN")
RAPIDAPI_HOST = os.getenv("TWITTER_HOST")

def fetch_twitter(query="AI", limit=10):
    """
    Fetch tweets from Twitter using RapidAPI or official API
    Returns list of tweets with user info
    """
    if not (RAPIDAPI_KEY or TWITTER_BEARER):
        print("⚠️ Twitter: No API keys found. Check RAPIDAPI_KEY or TWITTER_BEARER_TOKEN in .env")
        return []

    # Try RapidAPI first
    if RAPIDAPI_KEY:
        url = "https://twitter-api45.p.rapidapi.com/search.php"
        headers = {
            "X-RapidAPI-Key": RAPIDAPI_KEY,
            "X-RapidAPI-Host": RAPIDAPI_HOST
        }
        params = {"query": query, "search_type": "Top"}
    else:
        # Fallback to official API
        url = "https://api.twitter.com/2/tweets/search/recent"
        headers = {"Authorization": f"Bearer {TWITTER_BEARER}"}
        params = {"query": query, "max_results": limit}

    try:
        resp = requests.get(url, headers=headers, params=params, timeout=30)
        
        if resp.status_code == 429:
            print("⚠️ Twitter: Rate limit exceeded. Try again later.")
            return []
        elif resp.status_code == 403:
            print("⚠️ Twitter: Authentication failed. Check your API keys.")
            return []
        
        resp.raise_for_status()
        j = resp.json()

        results = []

        # Handle different response structures
        entries = []
        if isinstance(j, list):
            entries = j
        else:
            entries = j.get("tweets") or j.get("data") or j.get("statuses") or j.get("timeline") or []
            if not entries and "result" in j:
                try:
                    entries = j["result"]["timeline"]["instructions"][0]["entries"]
                except (KeyError, TypeError, IndexError):
                    pass

        for entry in entries:
            if isinstance(entry, dict):
                # Check if it's the old nested structure
                if "content" in entry:
                    try:
                        tweet_result = (
                            entry["content"]["itemContent"]["tweet_results"]["result"]["legacy"]
                        )
                        user_result = (
                            entry["content"]["itemContent"]["tweet_results"]["result"]["core"]["user_results"]["result"]["legacy"]
                        )
                        username = user_result.get("screen_name", "")
                        name = user_result.get("name", "")
                        profile_pic = (
                            user_result.get("profile_image_url_https", "") or
                            user_result.get("profile_image_url", "")
                        )
                        text = tweet_result.get("full_text", "")
                        timestamp = tweet_result.get("created_at", "")
                        tweet_id = tweet_result.get("id_str", "")
                    except (KeyError, TypeError):
                        continue
                else:
                    # Assume flat structure for twitter-api45
                    username = entry.get("screen_name", "")
                    name = entry.get("name", "")
                    profile_pic = entry.get("profile_image_url", "")
                    text = entry.get("text", "")
                    timestamp = entry.get("created_at", "")
                    tweet_id = str(entry.get("tweet_id", ""))

                results.append({
                    "platform": "twitter",
                    "username": username,
                    "name": name,
                    "profile_pic": profile_pic,
                    "timestamp": timestamp,
                    "text": text,
                    "url": f"https://twitter.com/{username}/status/{tweet_id}" if tweet_id else ""
                })

        return results

    except requests.exceptions.HTTPError as e:
        print("Twitter241 HTTPError:", resp.status_code, resp.text)
        return []
    except Exception as e:
        print("Twitter241 error:", e)
        return []

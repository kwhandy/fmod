import json
import requests
from time import sleep

# Fal.ai Explore endpoint
BASE_URL = "https://fal.ai/explore/search"

# Target categories
CATEGORIES = ["text-to-image", "image-to-image", "image-to-3d", "image-to-json"]

# Headers (mimic browser)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}

def fetch_models(category):
    """Fetch models for a given category from Fal.ai explore endpoint."""
    url = f"{BASE_URL}?categories={category}"
    for attempt in range(3):  # retry up to 3 times
        try:
            r = requests.get(url, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                return r.json()
            else:
                print(f"[{category}] Non-200 response: {r.status_code}")
        except Exception as e:
            print(f"[{category}] Error: {e}")
        sleep(2)
    return {"results": []}

def main():
    all_models = {"models": []}

    for category in CATEGORIES:
        print(f"Fetching models for {category}...")
        data = fetch_models(category)
        results = data.get("results", [])

        for item in results:
            model_entry = {
                "model": item.get("id"),
                "task": category,
                "name": item.get("name"),
                "author": item.get("author", ""),
                "description": item.get("description", ""),
                # Pricing is not available in this endpoint
                "pricing": None
            }
            all_models["models"].append(model_entry)

    # Save filtered models
    with open("filtered_fal_ai_models.json", "w") as f:
        json.dump(all_models, f, indent=2)

    print("✅ Done. Saved to filtered_fal_ai_models.json")

if __name__ == "__main__":
    main()

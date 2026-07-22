import requests

from config import API_KEY, BASE_URL


def search_places(lat, lon, radius, category, limit=50):
    """
    指定地点から半径radius(m)以内の施設を取得
    """

    params = {
        "categories": category,
        "filter": f"circle:{lon},{lat},{radius}",
        "bias": f"proximity:{lon},{lat}",
        "limit": limit,
        "apiKey": API_KEY
    }

    r = requests.get(BASE_URL, params=params)

    r.raise_for_status()

    return r.json()["features"]
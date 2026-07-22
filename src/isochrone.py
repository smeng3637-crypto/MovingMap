import requests
from config import API_KEY


def get_isochrone(lat, lon, time_minutes=30):
    url = "https://api.geoapify.com/v1/isoline"

    params = {
        "lat": lat,
        "lon": lon,
        "type": "time",
        "mode": "drive",
        "range": time_minutes * 60,  # 秒に変換
        "apiKey": API_KEY
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    return response.json()
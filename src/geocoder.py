import requests
from config import API_KEY


def geocode(address):
    url = "https://api.geoapify.com/v1/geocode/search"

    params = {
        "text": address,
        "apiKey": API_KEY
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    if len(data["features"]) == 0:
        return None

    coordinates = data["features"][0]["geometry"]["coordinates"]

    return coordinates
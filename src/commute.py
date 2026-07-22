import requests

from config import API_KEY


def get_commute_time(start_lat, start_lon, end_lat, end_lon):

    url = "https://api.geoapify.com/v1/routing"

    params = {
        "waypoints": f"{start_lat},{start_lon}|{end_lat},{end_lon}",
        "mode": "drive",
        "apiKey": API_KEY
    }

    r = requests.get(url, params=params)
    r.raise_for_status()

    data = r.json()

    props = data["features"][0]["properties"]

    distance = props["distance"]
    minutes = props["time"] / 60

    return distance, minutes
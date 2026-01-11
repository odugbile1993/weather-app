import os
import requests

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def geocode_location(location: str):
    url = "http://api.openweathermap.org/geo/1.0/direct"
    params = {
        "q": location,
        "limit": 1,
        "appid": API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    if not data:
        raise ValueError("Location not found")

    return data[0]["lat"], data[0]["lon"]

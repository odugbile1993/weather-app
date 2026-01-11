import os
import requests

API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_weather_by_coordinates(lat: float, lon: float):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": lat,
        "lon": lon,
        "units": "metric",
        "appid": API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    return {
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
        "city": data["name"]
    }


def get_5_day_forecast(lat: float, lon: float):
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        "lat": lat,
        "lon": lon,
        "units": "metric",
        "appid": API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    forecast = {}

    for item in data["list"]:
        date = item["dt_txt"].split(" ")[0]

        if date not in forecast:
            forecast[date] = {
                "temp_sum": 0,
                "count": 0,
                "description": item["weather"][0]["description"]
            }

        forecast[date]["temp_sum"] += item["main"]["temp"]
        forecast[date]["count"] += 1

    clean_forecast = []
    for date, values in forecast.items():
        clean_forecast.append({
            "date": date,
            "avg_temperature": round(values["temp_sum"] / values["count"], 2),
            "description": values["description"]
        })

    return clean_forecast[:5]

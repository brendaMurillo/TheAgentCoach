# tool_weather.py
# Current weather tool for an agent using Open-Meteo

from langchain_core.tools import tool
import requests


@tool
def get_weather(city: str) -> str:
    """
    Get the current temperature for a city, for example 'Tokyo' or 'London'.
    """
    # Step 1: turn the city name into latitude/longitude
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1},
    ).json()

    if not geo.get("results"):
        return f"Could not find city '{city}'."

    lat = geo["results"][0]["latitude"]
    lon = geo["results"][0]["longitude"]

    # Step 2: ask for the current weather at those coordinates
    weather = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "current_weather": True,
        },
    ).json()

    temp = weather["current_weather"]["temperature"]

    return f"The current temperature in {city} is {temp}°C."


if __name__ == "__main__":
    city = input("Enter a city: ")

    result = get_weather.invoke({"city": city})

    print("\nWeather:\n")
    print(result)
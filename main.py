import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

if not API_KEY:
    print("Error: API key not found. Check your .env file.")
    exit()

def get_weather(city):
    url = "https://api.weatherapi.com/v1/current.json"
    params = {
        "key": API_KEY,
        "q": city
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        city_name = data["location"]["name"]
        country = data["location"]["country"]
        temp_c = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]

        print(f"\nWeather in {city_name}, {country}")
        print(f"Temperature: {temp_c}°C")
        print(f"Condition: {condition}")

    except requests.exceptions.HTTPError:
        print("Invalid city name or API issue.")
    except requests.exceptions.RequestException:
        print("Network error occurred.")
    except KeyError:
        print("Unexpected response from API.")

city = input("Enter city name: ")
get_weather(city)
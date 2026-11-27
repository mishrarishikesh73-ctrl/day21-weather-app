
import requests


def get_weather(city):
    try:
        # Step 1: Find city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        response = requests.get(geo_url, params=geo_params, timeout=10)
        response.raise_for_status()

        locations = response.json().get("results")

        if not locations:
            print("City not found!")
            return

        location = locations[0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        # Step 2: Get weather information
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m,weather_code"
        }

        response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )
        response.raise_for_status()

        data = response.json()
        current = data["current"]

        print("\n====== WEATHER REPORT ======")
        print("City:", location["name"])
        print("Country:", location.get("country", "Unknown"))
        print("Temperature:", current["temperature_2m"], "°C")
        print("Feels Like:", current["apparent_temperature"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Wind Speed:", current["wind_speed_10m"], "km/h")
        print("Weather Code:", current["weather_code"])
        print("Time:", current["time"])

    except requests.RequestException as error:
        print("Network/API error:", error)

    except (KeyError, ValueError):
        print("Unable to read weather information!")


print("====== WEATHER INFORMATION APP ======")

city = input("Enter city name: ").strip()

if city:
    get_weather(city)
else:
    print("Please enter a city name!")

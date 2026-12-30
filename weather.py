
import requests

# API URLs
geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
weather_url = "https://api.open-meteo.com/v1/forecast"

city = input("Enter city name: ")

try:
        geo_params = {"name": city,"count": 1,"language": "en","format": "json"}

        geo_response = requests.get(geocoding_url,params=geo_params,timeout=10)

        geo_response.raise_for_status()
        geo_data = geo_response.json()
        if not geo_data.get("results"):
            print("City not found! Please enter a valid city.")

        else:
            location = geo_data["results"][0]

            latitude = location["latitude"]
            longitude = location["longitude"]
            city_name = location["name"]

            weather_params = {"latitude": latitude,"longitude": longitude,"current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m","timezone": "auto"}
            weather_response = requests.get(weather_url,params=weather_params,timeout=10)
            weather_response.raise_for_status()
            weather_data = weather_response.json()
            current = weather_data["current"]

            print("\nCURRENT WEATHER")
            print("City:", city_name)
            print("Temperature:", current["temperature_2m"], "°C")
            print("Feels Like:", current["apparent_temperature"], "°C")
            print("Humidity:", current["relative_humidity_2m"], "%")
            print("Wind Speed:", current["wind_speed_10m"], "km/h")

except requests.exceptions.ConnectionError:
        print("No internet connection! Check your network.")

except requests.exceptions.Timeout:
        print("Request timed out! Please try again.")

except requests.exceptions.HTTPError:
        print("Weather API returned an HTTP error.")

except requests.exceptions.RequestException:
        print("Network error! Unable to fetch weather.")

except (ValueError, KeyError, TypeError):
        print("Unexpected or invalid data received from the API.")

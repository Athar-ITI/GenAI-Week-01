import os
import requests
from dotenv import load_dotenv


# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

BASE_URL = "https://api.weatherapi.com/v1/current.json"


class Weather:
    """Store weather information for a city."""

    def __init__(self, city, country, temperature,
                 feels_like, humidity, description):

        self.city = city
        self.country = country
        self.temperature = temperature
        self.feels_like = feels_like    
        self.humidity = humidity
        self.description = description

    def display_summary(self):
        """Print a formatted weather summary."""

        print("\n" + "=" * 40)
        print("          WEATHER SUMMARY")
        print("=" * 40)
        print(f"City: {self.city}, {self.country}")
        print(f"Temperature: {self.temperature}°C")
        print(f"Feels Like: {self.feels_like}°C")
        print(f"Humidity: {self.humidity}%")
        print(f"Weather: {self.description}")
        print("=" * 40)


def fetch_weather(city):
    """Fetch weather data from WeatherAPI."""

    if not API_KEY:
        raise ValueError("API key not found. Check your .env file.")

    # API request parameters
    params = {
        "key": API_KEY,
        "q": city,
        "aqi": "no"
    }

    # Send GET request
    response = requests.get(
        BASE_URL,
        params=params,
        timeout=10
    )

    # Check if the request was successful
    response.raise_for_status()

    # Parse JSON response
    data = response.json()

    # Extract data and create a Weather object
    weather = Weather(
        city=data["location"]["name"],
        country=data["location"]["country"],
        temperature=data["current"]["temp_c"],
        feels_like=data["current"]["feelslike_c"],
        humidity=data["current"]["humidity"],
        description=data["current"]["condition"]["text"]
    )

    return weather


def main():
    city = input("Enter city name: ").strip()

    if not city:
        print("Please enter a valid city name.")
        return

    try:
        weather = fetch_weather(city)
        weather.display_summary()

    except requests.exceptions.HTTPError as error:
        print(f"API returned an error: {error}")

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")

    except (ValueError, KeyError, IndexError) as error:
        print(f"Error processing weather data: {error}")


if __name__ == "__main__":
    main()

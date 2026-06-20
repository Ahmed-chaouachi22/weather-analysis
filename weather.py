import requests
from time import sleep


class WeatherCollector:
    def __init__(self, api_key, cities, delay=1):
        self.api_key = api_key
        self.cities = cities
        self.delay = delay
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        self.cities_info = []

    def fetch_weather(self, city):
        url = f"{self.base_url}?q={city}&appid={self.api_key}&units=metric"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return {
                "City": city,
                "Temperature": data["main"]["temp"],
                "Weather": data["weather"][0]["description"],
                "Humidity": data["main"]["humidity"],
                "Wind Speed": data["wind"]["speed"],
                "lat": data["coord"]["lat"],
                "lon": data["coord"]["lon"]
            }
        else:
            print(f"Error for {city}: {response.status_code}")
            return None

    def collect(self):
        for city in self.cities:
            result = self.fetch_weather(city)
            if result:
                self.cities_info.append(result)
            sleep(self.delay)  # avoid rate limit

    def get_data(self):
        return self.cities_info

    def print_data(self):
        for city in self.cities_info:
            print(city)

weather_api ="8d23981a9b2e37bee1ccb68d50eecfc0"
tunisian_cities = [
    "Ariana",
    "Béja",
    "Ben Arous",
    "Bizerte",
    "Gabès",
    "Gafsa",
    "Hammamet",
    "Jendouba",
    "Kairouan",
    "Kasserine",
    "Kebili",
    "Kef",
    "Mahdia",
    "Manouba",
    "Médenine",
    "Monastir",
    "Nabeul",
    "Sfax",
    "Sidi Bouzid",
    "Siliana",
    "Sousse",
    "Tataouine",
    "Tozeur",
    "Tunis",
    "Zaghouan"
]

if __name__ == "__main__":
    weather_collector = WeatherCollector(weather_api, tunisian_cities)
    weather_collector.collect()
    weather_collector.print_data()
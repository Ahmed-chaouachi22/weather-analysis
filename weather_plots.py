from weather import WeatherCollector
import matplotlib.pyplot as plt
import pandas as pd

weather_api = "8d23981a9b2e37bee1ccb68d50eecfc0"

tunisian_cities = [
    "Ariana", "Béja", "Ben Arous", "Bizerte", "Gabès",
    "Gafsa", "Hammamet", "Jendouba", "Kairouan",
    "Kasserine", "Kebili", "Kef", "Mahdia", "Manouba",
    "Médenine", "Monastir", "Nabeul", "Sfax",
    "Sidi Bouzid", "Siliana", "Sousse", "Tataouine",
    "Tozeur", "Tunis", "Zaghouan"
]

collector = WeatherCollector(weather_api, tunisian_cities)
collector.collect()

data = collector.get_data()

df = pd.DataFrame(data)

plt.figure()
plt.bar(df["City"], df["Temperature"])
plt.xticks(rotation=90)
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.title("Temperature in Tunisian Cities")

plt.tight_layout()
plt.show()


norm = plt.Normalize(df['Temperature'].min(), df['Temperature'].max())
colors = plt.cm.coolwarm(norm(df['Temperature']))

plt.figure(figsize=(10, 8))
plt.barh(df['City'], df['Temperature'], color=colors)
plt.xlabel('Temperature (°C)')
plt.title('Temperatures in Tunisian Cities')
plt.tight_layout()
plt.show()
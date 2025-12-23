import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENWEATHER_API_KEY")

if not api_key:
    print("API key não encontrada")
    exit()

city = input("Enter city: ")

coordinates_data = requests.get(
    f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={api_key}"
)

geo_data = coordinates_data.json()

if not geo_data:
    print("Cidade não encontrada")
    exit()

lat = geo_data[0]['lat']
lon = geo_data[0]['lon']

weather_data = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather"
    f"?lat={lat}&lon={lon}&units=metric&appid={api_key}"
)

weather = weather_data.json()

main = weather['weather'][0]['main']
temp = weather['main']['temp']

print(f"{main} | {temp} °C")
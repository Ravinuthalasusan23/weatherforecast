import requests

def get_weather(city):
    api_key = "63cadda972c86e559ee1d9a1d606653f"  # Replace with your OpenWeatherMap API key
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data["cod"] == 200:
        main = data["main"]
        weather = data["weather"][0]
        print(f"\n📍 City: {city}")
        print(f"🌡️ Temperature: {main['temp']}°C")
        print(f"🌤️ Weather: {weather['main']} - {weather['description']}")
        print(f"💧 Humidity: {main['humidity']}%")
    else:
        print("❌ City not found. Please try again.")

# Ask user for city name
city = input("Enter city name: ")
get_weather(city)

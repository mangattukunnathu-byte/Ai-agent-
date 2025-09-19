# Offline weather dictionary
weather_data = {
    "kottayam": "Kottayam is warm and humid, around 29°C 🌤️",
    "london": "London is cloudy, around 18°C ☁️",
    "new york": "New York is sunny, around 25°C ☀️",
    "paris": "Paris has light rain, around 20°C 🌧️",
    "tokyo": "Tokyo is clear, around 27°C 🌸",
    "delhi": "Delhi is hot, around 35°C 🔥",
    "mumbai": "Mumbai is rainy, around 28°C 🌧️",
    "dubai": "Dubai is very hot, around 40°C 🔥",
    "sydney": "Sydney is breezy with sunshine, around 22°C 🌞",
    "berlin": "Berlin is cool, around 16°C 🌥️"
}

def get_weather(city: str):
    if not city or city.startswith("Please"):
        return "🌍 Please provide a valid city. Example: 'weather in London'."

    city = city.lower().strip()
    return weather_data.get(city, f"Sorry, I don’t have weather info for {city.capitalize()}.")

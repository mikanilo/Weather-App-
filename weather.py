import requests

API_KEY = "xxxxxxxxxxxxxxxxx"# Replace with your actual OpenWeatherMap key  
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name: ")
request_url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=imperial"

response = requests.get(request_url)

if response.status_code == 200:
    data = response.json()
    weather = data['weather'][0]['description']
    temp = data['main']['temp']
    print(f"Weather in {city}: {weather}")
    print(f"Temperature: {temp}°F")
else:
    print("An error occurred. Please check the city name.")

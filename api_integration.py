import requests

def get_weather(city, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    if response.status_code == 200:
        print("Temperature:", data["main"]["temp"], "°C")
        print("Weather:", data["weather"][0]["description"])
    else:
        print("Error fetching data")

if __name__ == "__main__":
    city = input("Enter city: ")
    api_key = "YOUR_API_KEY"
    get_weather(city, api_key)

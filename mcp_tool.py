import requests

def get_weather(city):
    api_key = "e9c19eb8def66a1ed45ca447f90864aa"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    res = requests.get(url)
    data = res.json()

    return {
        "city": city,
        "temp": data["main"]["temp"],
        "condition": data["weather"][0]["description"]
    }
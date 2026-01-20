# import requests
# city_name= 'New Delhi'
# API_Key='1cc05ec7771434d0ba5ec871093630b3'
# url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_Key}&units=metric'


# response=requests.get(url)
# if response.status_code == 200:
#     print('yes we hit')



import requests

def get_weather(city):
    api_key = "5962244474b821e9055efb4719716784"  # your real API key
    base_url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(base_url, params=params)

    if response.status_code == 200:
        data = response.json()

        weather = data["weather"][0]["description"].title()
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        country = data["sys"]["country"]

        print("\n🌤 Weather Information")
        print("---------------------")
        print(f"City: {city}, {country}")
        print(f"Condition: {weather}")
        print(f"Temperature: {temp} °C")
        print(f"Feels Like: {feels_like} °C")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed} m/s")

    else:
        print("\n❌ City not found or API error.")
        print("Status Code:", response.status_code)
        print("Response:", response.text)

def main():
    print("=== Python Weather App ===")
    city = input("Enter city name: ")
    get_weather(city)

if __name__ == "__main__":
    main()

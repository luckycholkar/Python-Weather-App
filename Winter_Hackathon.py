
# so this is the beginning of my winter hackathon project , It's Gonna be fun !
import requests #to make http request
#using Free Weather API
API_KEY = "12a52b6f4abe309825f0a9ded86e3499"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

#parameters sent to api
def get_weather(city):
    params = {
        "q": city, # city name
        "appid": API_KEY, #API Key input
        "units": "metric" # Temperature in Degree Celsius
    }

    response = requests.get(BASE_URL, params=params) # get request to the API

    if response.status_code == 200: # if the request is successful then do the following
        data = response.json()
    # Extract required information
        city_name = data["name"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        condition = data["weather"][0]["description"]

        print("\n🌦️ Weather Information")
        print("----------------------")
        print(f"City: {city_name}")
        print(f"Temperature: {temp} °C")
        print(f"Condition: {condition.capitalize()}")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed} m/s")
# if the city written wrong then a error would appear saying "Error Fetching weather data or the API is not found "
    else:

        print("\n❌ Error fetching weather data")
        print("Status code:", response.status_code)
        print("Response:", response.json())

# Python Program
if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city) # Calling the weather function


# END OF THE PROGRAM , Author = Pushpendra Kumar
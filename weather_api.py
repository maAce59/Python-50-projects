import os
import csv
import requests
from datetime import datetime 

API_KEY = ""
FILENAME = 'weatherApi.csv'

if not os.path.exists(FILENAME) or os.path.getsize(FILENAME) == 0:
    with open(FILENAME, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["City", "Country", "Temperature", "Weather", "Clouds", "Humidity", "wind speed", "Visibility", "Recorded Time"])



def get_lat_lon():
    city_name = input("City name: ").strip()

    url = "https://api.openweathermap.org/geo/1.0/direct"
    params = {
        "q": f"{city_name}, NP",
        "limit": 1,
        "appid": API_KEY
    }

    response = requests.get(url, params=params)

    data = response.json()
    
    city_lat = data[0]['lat']
    city_lon = data[0]['lon']
   
    print(f"Lat: {city_lat} , Lon: {city_lon}")

    weather(city_lat, city_lon)





def weather(lat, lon):
 

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        'lat': lat,
        'lon': lon,
        'units': "metric",
        'appid': API_KEY
    }
    response = requests.get(url, params = params)
    data = response.json()
    weather_condition = data["weather"][0]["description"]
    temperature = data["main"]["temp"]
    visibility = data["visibility"]
    humidity = data["main"]["humidity"]
    clouds = data["clouds"]["all"]
    wind = data["wind"]["speed"]
    country = data['sys']['country']
    city = data['name']

    saveIntoCSV(city, country, temperature, weather_condition, clouds, humidity, wind, visibility)

    print("\n")
    print("-" * 40)
    print(f"Weather Data for {city}, {country}")
    print(f"Weather:     {weather_condition}")
    print(f"Temperature: {temperature}°C")  
    print(f"Humidity:    {humidity}%")
    print(f"Clouds:      {clouds}%")
    print(f"Wind speed:  {wind} m/s")
    print(f"Visibility:  {visibility/1000:.1f}km ({visibility} m)")
    print("-" * 40)
    

def saveIntoCSV(city, country, temperature, weather, clouds, humidity, windspeed, visibility):
    with open(FILENAME, 'a', encoding='utf-8', newline= '') as f:
        writer = csv.writer(f)
        writer.writerow([city, country, temperature, weather, clouds, humidity, windspeed, visibility, datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")])


def displayRecords():
    with open(FILENAME, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for individual_record in reader:
            if not any(x and x.strip() for x in individual_record.values()):
                continue
            print(f"For {individual_record['City']}, {individual_record['Country']} at {individual_record['Recorded Time']}, The temperature is  {individual_record['Temperature']}°C with {individual_record['Weather']} and {individual_record["Clouds"]}% cloud coverage. The humidity is {individual_record["Humidity"]}% with visibility of {int(individual_record["Visibility"])/1000:.1f}km ({individual_record["Visibility"]} m and wind speed of {individual_record["wind speed"]} m/s")


displayRecords()

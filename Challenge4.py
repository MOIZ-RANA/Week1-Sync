import requests


cities=["Multan","Lahore","Faisalabad","Karachi"]
def weatherapp():
    for city in cities:
        params={
            "key": "b91949b8a95b4b52bf7130520262404",
            "q": city
        }
        r=requests.get("https://api.weatherapi.com/v1/current.json", params)
        data=r.json()
        city=data["location"]["name"]
        humidity=data["current"]["humidity"]
        temprature=data["current"]["temp_c"]
        print(city)
        print(humidity)
        print(temprature)
weatherapp()

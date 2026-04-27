import requests
import pandas as pd
from datetime import datetime
cities=["Multan"]
lists=[]
for city in cities:
    params={
        "key": "b91949b8a95b4b52bf7130520262404",
        "q": city
    }
    rest=requests.get("https://api.weatherapi.com/v1/current.json", params)
    # print(rest.json())
    data=rest.json()
    row={
        "city":data["location"]["name"],
        "temp":data["current"]["temp_c"],
        "humidity":data["current"]["humidity"]
    }
    lists.append(row)
df=pd.DataFrame(lists)
df["timestamp"]=datetime.now()
print(df)
df.to_csv("CityData.csv")



import urllib.request
import json

city = input("enter the city , and info about weather : ")
url = f"https://wttr.in/{city}?format=j1"

try:
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())

    current = data["current_condition"][0]
    temp = current["temp_C"]
    feel = current["FeelsLikeC"]
    desc = current["weatherDesc"][0]["value"]
    humidity = current["humidity"]

    print(f"\n----- {city} -----")
    print(f"Temperature {temp}C")
    print(f"Mehsoos ho raha hai {feel}C")
    print(f"Mausam {desc}")
    print(f"Humidity {humidity}")

    if city.lower() == "istanbul":
        print("The weather of Istanbul is so cold, please wear jacket")

except:
    print("Internet not working please try again")

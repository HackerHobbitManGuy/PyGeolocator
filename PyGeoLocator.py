import requests

ip = input("IP: ")
url = f"http://ip-api.com/json/{ip}"

data = requests.get(url).json()

if data["status"] == "success":
    print("IP:", ip)
    print("Latitude:", data["lat"])
    print("Longitude:", data["lon"])
else:
    print("Lookup failed:", data["message"])

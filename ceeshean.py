import requests
url = "https://sience.nasa.gov/planetary/apod"
params = {
    "api_key": "DEMO_KEY"
}
response = requests.get(url, params=params).json() #عشان هجيب منها بينات استخدمنا get
if response.status_code == 200:
    data = response.json()
    print(data)
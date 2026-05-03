import requests

city = input("Enter your city: ")

data = {
    "userId": "1",
    "location": city
}

response = requests.post("http://localhost:5003/plan", json=data)

print("Study Plan:")
print(response.json())

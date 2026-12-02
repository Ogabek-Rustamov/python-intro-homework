import requests

url = "https://api.agify.io/?name=michael"

response = requests.get(url)
data = response.json()

print("Name:", data.get("name"))
print("Predicted age:", data.get("age"))
print("Birthday:", data.get("birthday", "Not available"))

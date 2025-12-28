import requests
from datetime import datetime 
import os
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.environ.get("PIXELA_USERNAME")
TOKEN = os.environ.get("PIXELA_TOKEN")

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

# response = requests.post(url=pixela_endpoint, json=user_params )
# print(response.text)  

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id": "graph1",
    "name": "Cycling Graph",
    "unit": "km",
    "type": "float",
    "color": "ajisai",
}

headers = {
    "X-USER-TOKEN": TOKEN,
}

# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

habit_endpont = f"{pixela_endpoint}/{USERNAME}/graphs/{graph_config['id']}"
today = datetime(year=2025, month=12, day=2).strftime("%Y%m%d")

habit_config = {
    "date": today,
    "quantity": "15",
}

new_habit_endpont = f"{pixela_endpoint}/{USERNAME}/graphs/{graph_config['id']}/{today}"
new_habit_config = {
    "quantity": "20",
}

# response = requests.post(url=habit_endpont, json=habit_config, headers=headers)
# print(response.text) 

response = requests.delete(url=new_habit_endpont, headers=headers)
print(response.text)
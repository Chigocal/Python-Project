import requests
import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("OWM_API_KEY")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
account_sid = os.environ.get("TWILIO_SID")

longitude = 18.776510
latitude = 46.129089

parameter = {
    "lat":latitude,
    "lon":longitude,
    "appid":api_key,
    "cnt":4
}
will_rain = False
response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast", params=parameter)
response.raise_for_status()
weather_data = response.json()
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code)  < 700:
        will_rain = True
        
if will_rain:
    client = Client(account_sid, auth_token)

   
    
    message = client.messages.create(
    from_='whatsapp:+14155238886',
    body="It is going to rain today. Remember to bring an ☔",
    to='whatsapp:+2348089112298'
    )

    print(message.status )

 

import requests
from datetime import datetime
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

MY_LAT = 51.507351 # Your latitude
MY_LONG = -0.127758 # Your longitude

my_email = os.environ.get("MY_EMAIL")
password = os.environ.get("MY_PASSWORD")

def send_email():

    try:
        with smtplib.SMTP("smtp.gmail.com", 587, timeout=10) as connection:
            connection.ehlo()
            connection.starttls()
            connection.login(user=my_email, password=password)
            msg = f"Subject:ISS Overhead Alert!\n\nThe ISS is above you in the sky.\nLook up to see it."
            connection.sendmail(from_addr=my_email,
                             to_addrs="chigoziecaleb07@yahoo.com",
                             msg=msg)
    except smtplib.SMTPConnectError as e:
        print("SMTP connect error:", e)
    except Exception as e:
        print("Error sending email:", e)


response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()

iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])

#Your position is within +5 or -5 degrees of the ISS position.


parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

time_now = datetime.now()

#If the ISS is close to my current position
# and it is currently dark
# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.


if (MY_LAT - 5 <= iss_latitude <= MY_LAT + 5) and (MY_LONG - 5 <= iss_longitude <= MY_LONG + 5):
    if time_now.hour >= sunset or time_now.hour <= sunrise:
        send_email()

    else:
        print("ISS is not visible now")
else:
    print("ISS is not close to you now")
 
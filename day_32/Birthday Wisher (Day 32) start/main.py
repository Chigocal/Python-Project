import smtplib
import datetime as dt
import random
import os
from dotenv import load_dotenv

load_dotenv()

my_email = os.environ.get("MY_EMAIL")
password = os.environ.get("MY_PASSWORD")

def send_quote():

    try:
        with smtplib.SMTP("smtp.gmail.com", 587, timeout=10) as connection:
            connection.ehlo()
            connection.starttls()
            connection.login(user=my_email, password=password)
            msg = f"Subject:Motivational Quote\n\n{quote}"
            connection.sendmail(from_addr=my_email,
                             to_addrs="chigoziecaleb07@yahoo.com",
                             msg=msg)
    except smtplib.SMTPConnectError as e:
        print("SMTP connect error:", e)
    except Exception as e:
        print("Error sending email:", e)

with open("./day_32/Birthday Wisher (Day 32) start/quotes.txt", mode="r") as quote_file:
    quotes = quote_file.readlines()
    quote = random.choice(quotes)

    now = dt.datetime.now()
    day_of_week = now.weekday()
    if day_of_week == 6:
        send_quote()

    quote_file.close()
    
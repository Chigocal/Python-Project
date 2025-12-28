##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.

import datetime as dt
import smtplib
import random
import pandas
import os
from dotenv import load_dotenv

load_dotenv()

my_email = os.environ.get("MY_EMAIL")
password = os.environ.get("MY_PASSWORD")

def send_letter(recipient_email, content):

    try:
        with smtplib.SMTP("smtp.gmail.com", 587, timeout=10) as connection:
            connection.ehlo()
            connection.starttls()
            connection.login(user=my_email, password=password)
            msg = f"Subject:Happy Birthday!\n\n{content}"
            connection.sendmail(from_addr=my_email,
                             to_addrs=recipient_email,
                             msg=msg)
    except smtplib.SMTPConnectError as e:
        print("SMTP connect error:", e)
    except Exception as e:
        print("Error sending email:", e)

now = dt.datetime.now()
today = now.day
month = now.month

birthday_file = pandas.read_csv("./day_32/birthdays.csv")
for index,row in birthday_file.iterrows():
    if row["day"] == today and row["month"] == month: 
        name = row["name"]
        email = row["email"]
        rand = random.randint(1,3)
        with open(f"./day_32/letter_templates/letter_{rand}.txt", encoding="utf-8") as data_file:
            data = data_file.read()
            new_data = data.replace("[NAME]", name)
            send_letter(email, new_data)

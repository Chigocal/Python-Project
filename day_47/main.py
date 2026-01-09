from bs4 import BeautifulSoup
import requests
import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

URL = "https://appbrewery.github.io/instant_pot/"
live_url =  "https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6"
MAIL_PROVIDER_SMTP_ADDRESS = os.environ.get("MAIL_PROVIDER_SMTP_ADDRESS")
MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Cache-Control": "max-age=0",
}

response = requests.get(URL, headers=headers)
website_html = response.text

soup = BeautifulSoup(website_html, "html.parser")
price_tag = soup.select_one(selector="p.a-spacing-none.a-text-left.a-size-mini.twisterSwatchPrice")
title_tag = soup.find(name="span", id="productTitle")

price = price_tag.getText().strip()
price_slice = float(price.split("$")[1])
title = " ".join(title_tag.getText().split())

print(title)
print(price_slice)



def send_emails():
    with smtplib.SMTP(MAIL_PROVIDER_SMTP_ADDRESS, port=587) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs="chigoziecaleb111@gmail.com",
            msg=f"Subject:Amazon Price Alert!\n\n{title} is now {price}\n{live_url}".encode('utf-8')
            )

if price_slice < 100:
    send_emails()

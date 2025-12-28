import requests
from newsapi import NewsApiClient
from twilio.rest import Client
import os
from dotenv import load_dotenv

load_dotenv()

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

stock_api_key = os.environ.get("ALPHA_VANTAGE_API_KEY")
news_api_key = os.environ.get("NEWS_API_KEY")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
account_sid = os.environ.get("TWILIO_SID")

parameters={
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK,
    "apikey":stock_api_key
}
response = requests.get(url="https://www.alphavantage.co/query", params=parameters)
response.raise_for_status()
time_series = response.json()["Time Series (Daily)"]
dates = sorted(time_series.keys(), reverse=True)
latest_date = dates[0]
previous_date = dates[1]
close_price_today = time_series[latest_date]["4. close"]
close_price_yesterday = time_series[previous_date]["4. close"]
difference = abs(float(close_price_today) - float(close_price_yesterday))
diff_percent = (difference / float(close_price_yesterday)) * 100

if diff_percent > 5:
    newsapi = NewsApiClient(api_key=news_api_key)
    articles = newsapi.get_everything(q=COMPANY_NAME,
                                      from_param=previous_date,
                                      to=latest_date,
                                      language='en',
                                      sort_by='relevancy')
    three_articles = articles['articles'][:3]
    for article in three_articles:
        title = article['title']
        description = article['description']


        client = Client(account_sid, auth_token)

        message = client.messages.create(
        from_='whatsapp:+14155238886',
        body=f"TSLA: 🔺{diff_percent}%\nHeadline: {title}\nBrief: {description}",
        to='whatsapp:+2348089112298'
        )   

        print(message.status )

 

    

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number. 


#Optional: Format the SMS message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""


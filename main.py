import math
import requests
from datetime import datetime, timedelta
from twilio.rest import Client

STOCK_NAME = "TSLA" # ENTER STOCK SYMBOL
COMPANY_NAME = "Tesla Inc" # ENTER COMPANY NAME

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
STOCK_API = "" #Enter your Alpha Vantage API key here
NEWSPAPER_API = "" #Enter your News API key here

stock_params = {
    "function": "GLOBAL_QUOTE",
    "symbol": STOCK_NAME,
    "apikey": STOCK_API
}

# ****************** ENTER TWILIO ACCOUNT SID, AUTH TOKEN, and API Endpoint ************************
# Go to twilio.com and sign up for an account. Get your ACCOUNT SID and AUTH TOKEN from twilio console

account_sid = "" #Enter your Twilio Account SID here
auth_token = "" #Enter your Twilio Auth Token here
client = Client(account_sid, auth_token)


## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
response = requests.get(url="https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=TSLA&apikey=SGL68FI0USTOE6PK")
stock_data = response.json()


def yesterday(frmt='%Y-%m-%d', string=True, days_before=0):
    yesterday = datetime.now() - timedelta(days_before)
    if string:
        return yesterday.strftime(frmt)
    return yesterday


yesterday_stock = stock_data["Time Series (Daily)"][yesterday(days_before=2)]
yesterday_close = float(yesterday_stock["4. close"])

day_bef = stock_data["Time Series (Daily)"][yesterday(days_before=3)]
day_bef_close = float(day_bef["4. close"])

close_difference = 5

newspaper_header = {
    "X-Api-Key": NEWSPAPER_API
}

newspaper_params = {
    "qInTitle": COMPANY_NAME
}

if close_difference >= 5:
    newspaper_response = requests.get(url=NEWS_ENDPOINT, headers=newspaper_header, params=newspaper_params)
    articles = newspaper_response.json()["articles"]
    first_three = articles[:3]
    formatted_articles = message_list = [f"Headline: {article['title']}.\nBrief: {article['description']}" for article in first_three]

    for article in formatted_articles:
        message = client.messages.create(
            body=f"{STOCK_NAME}: 🔻{math.ceil(close_difference)}\n{article}",
            from_="" #Twilio number,
            to="" #Your phone number,
        )
        print(message.error_message)
        print(message.status)



import json
import requests
import time
from datetime import datetime
from requests_oauthlib import OAuth1
from dotenv import load_dotenv
import os

# ========== SETTINGS ==========
load_dotenv()

START_DATE = "2020-08-01"
END_DATE = "2021-02-06"

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
ACCESS_SECRET = os.getenv("ACCESS_SECRET")

auth = OAuth1(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)

# ========== DELETE FUNCTION ==========
def delete_tweets():
    with open("tweets.json", "r", encoding="utf-8") as file:
        tweets = json.load(file)

    for tweet in tweets:
        tweet_data = tweet.get("tweet", {})
        tweet_id = tweet_data.get("id")
        created_at = tweet_data.get("created_at")

        if not created_at:
            print(f"Skipping tweet (no date): {tweet_id}")
            continue

        try:
            tweet_date = datetime.strptime(created_at, "%a %b %d %H:%M:%S %z %Y")
        except Exception as e:
            print(f"Skipping tweet (invalid date): {e}")
            continue

        start = datetime.strptime(START_DATE, "%Y-%m-%d").replace(tzinfo=tweet_date.tzinfo)
        end = datetime.strptime(END_DATE, "%Y-%m-%d").replace(tzinfo=tweet_date.tzinfo)

        if start <= tweet_date <= end:
            del_url = f"https://api.twitter.com/1.1/statuses/destroy/{tweet_id}.json"
            response = requests.post(del_url, auth=auth)

            if response.status_code == 200:
                print(f"✅ Deleted tweet: {tweet_id}")
            else:
                print(f"❌ Failed to delete {tweet_id}: {response.text}")

            time.sleep(2)

# ========== RUN IT ==========
if __name__ == "__main__":
    delete_tweets()
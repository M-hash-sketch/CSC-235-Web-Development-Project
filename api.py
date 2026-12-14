import os
import requests

API_KEY = os.environ.get("API_FOOTBALL_KEY")

API_URL = "https://v3.football.api-sports.io/teams"


def get_teams():

    if not API_KEY:
        print("API key is missing.")
        return []

    headers = {
        "x-apisports-key": API_KEY
    }

    parameters = {
        "country": "Argentina"
    }

    response = requests.get(
        API_URL,
        headers=headers,
        params=parameters
    )

    print("Status Code:", response.status_code)
    print("API Response:", response.text)

    if response.status_code == 200:
        data = response.json()
        return data["response"]

    else:
        return []

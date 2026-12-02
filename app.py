import requests
import time
import os

def clear():
    os.system('cls')

def get_questions():
    url = "https://opentdb.com/api.php?amount=10"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        print(data)
    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
    return data
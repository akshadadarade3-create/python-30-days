
import requests
try:
    response = requests.get("https://v2.jokeapi.dev/joke/Any?type=twopart",timeout=10)

    response.raise_for_status()
    data = response.json()
    print("Setup:", data["setup"])
    print("Punchline:", data["delivery"])

except requests.exceptions.ConnectionError:
    print("No internet connection!")

except requests.exceptions.Timeout:
    print("Request timed out! Try again.")

except requests.exceptions.HTTPError:
    print("Something went wrong with the API request.")

except requests.exceptions.RequestException as e:
    print("Error:", e)


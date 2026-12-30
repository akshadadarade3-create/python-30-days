
import requests

username = input("Enter GitHub username: ").strip()
url = f"https://api.github.com/users/{username}"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    profile = response.json()

    print("\n GITHUB PROFILE")
    print("Username:", profile["login"])
    print("Name:", profile.get("name") or "Not provided")
    print("Bio:", profile.get("bio") or "Not provided")
    print("Location:", profile.get("location") or "Not provided")
    print("Public Repositories:", profile["public_repos"])
    print("Followers:", profile["followers"])
    print("Following:", profile["following"])
    print("Profile URL:", profile["html_url"])

except requests.exceptions.ConnectionError:
    print("No internet connection!")

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.HTTPError:
    if response.status_code == 404:
        print("GitHub user not found!")
    else:
        print("GitHub API error:", response.status_code)

except requests.exceptions.RequestException:
    print("Something went wrong!")

except (ValueError, KeyError):
    print("Invalid response received from GitHub.")

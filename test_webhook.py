import requests


user_message = "add a task that i have to work in CA project tomorrow at 9 pm also add a calender event for the same"

request_message = {"message": user_message}

url = "https://digressional-pandora-excludible.ngrok-free.dev/webhook-test/b391cc7b-2a04-42fd-9678-355f48eda0ce"

response = requests.post(url, json=request_message, headers={"ngrok-skip-browser-warning": "69420"})

print("Status Code:", response.status_code)

try:
    print("Response JSON Output:", response.json()[0]["output"])
except requests.exceptions.JSONDecodeError:
    print("Failed to decode JSON. Response text was:")
    print(response.text)
except Exception as e:
    print(f"Error accessing JSON output: {e}. Raw response: {response.text}")
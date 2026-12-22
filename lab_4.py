import requests

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url)                         # send GET request
    response.raise_for_status()                          # check for errors

    data = response.json()                               # JSON to Python list
    user = data[0]                                       # first user

    print("User Details")
    print("------------")
    print("Name         :", user["name"])
    print("Username     :", user["username"])
    print("Email        :", user["email"])
    print("Phone Number :", user["phone"])
    print("Company Name :", user["company"]["name"])     # nested dictionary
    print("City         :", user["address"]["city"])     # nested dictionary

except requests.exceptions.RequestException as e:
    print("Error:", e)
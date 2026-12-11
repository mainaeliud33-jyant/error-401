import os
import requests
from dotenv import load_dotenv

load_dotenv

api_key = os.getenv("REST_COUNTRIES_KEY")
url = 'https://api.restcountries.com/countries/v5?q=kenya'
headers = {'Authorization': F'Bearer {api_key}'}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    kenya = data["data"]["objects"][0]

    name = kenya["names"]["common"]
    capital = kenya["capitals"][0]["name"]
    population = kenya.get("population", 0)
    languages_list = kenya.get("languages", [])
    
    # Handles currencies whether it is a dictionary or list in v5
    currencies = kenya.get("currencies", {})
    currency = list(currencies.keys())[0] if isinstance(currencies, dict) else currencies[0]
    language_names = [lang.get("name") for lang in languages_list if lang.get("name")]
    languages_str = ", ".join(language_names) if language_names else "N/A"

    print(f"Country: {name}")
    print(f"Capital: {capital}")
    print(f"Population: {population:,}")
    print(f"Currency: {currency}")
    print(f"Official Language: {languages_str}")
else:
    print("Request failed. Status:", response.status_code)

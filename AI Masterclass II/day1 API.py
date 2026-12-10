import requests
url = 'https://api.restcountries.com/countries/v5?q=congo'
headers = {'Authorization': 'Bearer rc_live_0c268ffd2ef74ef389a214f680f786f6'}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    congo = data["data"]["objects"][0]

    name = congo["names"]["common"]
    capital = congo["capitals"][0]["name"]
    population = congo.get("population", 0)
    languages_list = congo.get("languages", [])
    
    # Handles currencies whether it is a dictionary or list in v5
    currencies = congo.get("currencies", {})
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

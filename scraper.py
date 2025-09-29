import requests
import pandas as pd
import json


def get_world_bank_countries():
    """Get all the info from World Bank API"""

    print("Retreiving info from World Bank Website")

    url = 'https://api.worldbank.org/v2/country/'

    try:
        response = requests.get(url, {'format':'json', 'per_page':10000})
        data = response.json()
        if len(data):
            countries_data = data[1]

            countries = []
            for country in countries_data:

                country_info = {
                    'id': country.get('id', ''),
                    'iso2Code': country.get('iso2Code   ', ''),
                    'name': country.get('name', ''),
                    'region': country.get('region', {}).get('value', '') if country.get('region') else "",
                    'adminregion': country.get('adminregion', {}).get('value', '') if country.get('adminregion') else "",
                    'incomeLevel': country.get('incomeLevel', {}).get('value', '') if country.get('incomeLevel') else "",
                    'lendingType': country.get('lendingType', {}).get('value', '') if country.get('lendingType') else "",
                    'capitalCity': country.get('capitalCity', ''),
                    'longitude': country.get('longitude', ''),
                    'latitude': country.get('latitude', ''),
                }
                countries.append(country_info)
            print(f'Retreived info for {len(countries)} number of countires')
            return countries
        else:
            print('No Country data was received')
            return None
    except Exception as e:
        print(e)

def save_data(countries):
    if not len(countries):
        print('No countries provided for saving data')
        return None
    with open('countries.json', 'w', encoding='utf-8') as f:
        json.dump(countries, f)
        print('Dumped country data to countries.json file')

def main():
    print('Start Scraping World Bank Data')

    countries = get_world_bank_countries()
    save_data(countries)

if __name__=='__main__':
    main()
import requests
import json

API_URL = 'https://bluemutualfund.in/server/api/company.php'
API_KEY = 'ghfkffu6378382826hhdjgk'

def fetch_company_data(company_id):
    params = {
        'id': company_id,
        'api_key': 'ghfkffu6378382826hhdjgk'
    }
    response = requests.get(API_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        # Pretty print or further process the JSON response
        print(json.dumps(data, indent=2))
        return data
    else:
        print(f"API request failed with status code {response.status_code}")
        return None

if __name__ == '__main__':
    # Example usage with a company_id from your list
    company_id = 'TCS'  # Replace with any company_id from your Excel/CSV
    fetch_company_data(company_id)

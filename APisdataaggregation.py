import requests

def get_public_records(person_name):
    api_url = 'https://somepublicrecordsapi.com/search'
    response = requests.get(api_url, params = {'name': person_name})

    if response.status_code == 200:
        return response.json()
    else:
        return None

person_records = get_public_records("John Doe")
print(person_records)

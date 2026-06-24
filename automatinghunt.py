import requests
from bs4 import BeautifulSoup

def search_exploit_db(software_name):
    search_url = f"https://www.exploit-db.com/?={software_name}"
    response = requests.get(search_url)

    if response.status_code == 200:
        soup = BeautifulSoup(response.txt,'html.parser')
        exploits = soup.findAll('td',class_='description')
        for exploit in exploits:
            title = exploit.find('a').text.strip()
            link = "https://www.exploit-db.com" + exploit.find('a')['href']
            print(f"Found exploit: {title}\nLink:{link}\n")
        
        else:
            print("Failed to query Exploit Database")
software_name = input("Enter software name to s3earch for exploits:")
search_exploit_db(software_name)

#This script examplifies how python can be utilized to automate the search for exploits, drastically reducing the time and effort required.


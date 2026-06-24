import re
import requests

def harvest_emails(website_url):
    emails = set()
    response = requests.get(website_url)
    potential_emails = re.findall(r'[a-zA-ZO-9._%+-]+@[a-zA-ZO-9.-]+\.[a-zA-Z]{2,}',response.text)
    for email in potential_emails:
        emails.add(email)
    return emails

found_emails = harvest_emails('http://axample.com')
print(found_emails)

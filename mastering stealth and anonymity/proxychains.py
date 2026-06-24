import http.client

proxy_host = 'proxy_host_here:port'
conn = http.client.HTTPConnection(proxy_host)
conn.set_tunnel('www.targetwebsite.com')
conn.request("GET","/")
response = conn.getresponse()
print(response.status,response.reason)

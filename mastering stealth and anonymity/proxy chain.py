#proxychain - a sequence of two or more proxy servers that internet traffic is routed through,sequentially.
#this method obfuscates the original IP address and other identifying infor of the user by bouncing that traffic across various nodes.

import socks
import socket

from urllib.request import urlopen
#Configure SOCKS5 proxies
socks.set_default_proxy(socks.SOCK5,"first.proxy.address",port=1080)
socket.socket = socks.socksocket

#Add additional proxies to the chain

socks.add_proxy(socks.SOCK5,"second.proxy.address",port=1080)
socks.add_proxy(socks.SOCK5,"third.proxy.address",port=1080)

# attemp to access a webresource through the proxychain
try:
    response = urlopen('http://example.com')
    print(response.read().decode('utf-8'))
except Exception as e:
    print("Error accessing resource through proxychain",e)

#the snippet demonstrates how to configure a python script to route HTTP requests through a series of SOCK5 proxies

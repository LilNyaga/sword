# building a we sccrapper - this is the technique of automating data extraction from websites
# step 1 - build foundation with requests
import requests
page = requests.get('http://example.com')
html_content = page.content

#step 2 - parsing the html content with beautiful soup
#provides a navigable stracture to easily locate the data of intrest

from bs4 import BeautifulSoup
soup = BeautifulSoup(html_content,'html.paser')

#step 3 - extracting data..... with the HTML data parsed and stractured next step is to extract specific peices of data required
#this could be links,text,metadata to comments embedded in the webpage
#Extracting all hyperlinks from a webpage
for link in soup.find_all('a'):
    print(link.get('href'))

#step 4 - handling pagination and dynamic content
# many websites nowadays use pagination or dynamic loaded content using javascript,..which poses challenges in webscrapping
# for pagination - the scrapper must be configured to iterate through the page numbers or next page links
# dynamic content - tools like selenium can be used to simulate a real browser that can execute javascript and fetch dynamically loaded data

#step 5 - respecting Robots.txt
#  

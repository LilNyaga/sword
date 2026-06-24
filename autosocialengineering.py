import requests
from bs4 import BeautifulSoup

def scrape_forum_posts(forum_url, username):
    posts = []
    response = requests.get(forum_url, username):
    if response.status_code == 200:
        soup = BeautifulSoup(response.text,'html.parser')
        user_posts = soup.find_all('div',{'class':'post-content'},text=lambda text:'username'in text.lower())
        for post in user_posts:
            posts.append(post.text.strip())
        return posts
    
user_posts = scrape_forum_posts('http://exampleforum.com','username123')
print(user_posts)

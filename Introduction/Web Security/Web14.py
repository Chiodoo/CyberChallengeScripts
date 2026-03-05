import requests
from bs4 import BeautifulSoup, Comment

url = "http://web-14.challs.olicyber.it"

soup = BeautifulSoup(requests.get(url).text,"html.parser")

print("flag",soup.find_all(string=lambda string:isinstance(string, Comment)))
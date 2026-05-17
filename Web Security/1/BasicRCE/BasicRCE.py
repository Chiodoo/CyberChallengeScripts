import requests
from bs4 import BeautifulSoup

url = "http://basicrce.challs.cyberchallenge.it/"

soup = BeautifulSoup(requests.get(url).text,'html.parser')
print(soup.find_all(id=["textarea_div", "command", "status"]))
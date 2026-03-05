import requests
from bs4 import BeautifulSoup
import re

url = "http://web-13.challs.olicyber.it/"

soup = BeautifulSoup(requests.get(url).text, "html.parser")

flag = "flag{"

for tag in soup.find_all("span"):

    flag += tag.text

flag += "}"
print(flag)
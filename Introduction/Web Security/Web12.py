import requests
from bs4 import BeautifulSoup
import re

url = "http://web-12.challs.olicyber.it/"

soup = BeautifulSoup(requests.get(url).text, "html.parser")
                
print(soup.find(string=re.compile("flag")))
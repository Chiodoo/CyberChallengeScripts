import requests
from bs4 import BeautifulSoup
import re

url = "http://web-15.challs.olicyber.it"

soup = BeautifulSoup(requests.get(url).text,"html.parser")


for tag in soup.find_all(["link", "script"]):
    if(tag.get('href')!=None):
        soupHref = BeautifulSoup(requests.get(url+tag.get('href')).text, "html.parser")
        print(soupHref.find(string=re.compile("flag")))
    elif (tag.get('src')!=None):
        soupSrc = BeautifulSoup(requests.get(url+tag.get('src')).text, "html.parser")
        print(soupSrc.find(string=re.compile("flag")))
    else:
        continue
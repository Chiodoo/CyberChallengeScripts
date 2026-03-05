import requests
from bs4 import BeautifulSoup
import re

def allLinks(newTag):
    newSoup = BeautifulSoup(requests.get(url+newTag.get('href')).text,"html.parser")
    newFlag = re.match(flagFinder,newSoup.h1.string)

    if newFlag:
        return newFlag.group()
    else:
        for new in newSoup.find_all('a'):
            link = new.get('href')
            if link in links:
                continue
            else:
                links.add(link)
                result = allLinks(new)
                if result:
                    return result

flagFinder = r"flag\{.*?\}"

url = "http://web-16.challs.olicyber.it"

soup = BeautifulSoup(requests.get(url).text,"html.parser")

links = set()

flag = re.match(flagFinder,soup.h1.string)

if flag:
    print(flag.group())
else:
    for tag in soup.find_all('a'):
        links.add(tag.get('href'))
        result = allLinks(tag)
        if result:
            print(result)
            break
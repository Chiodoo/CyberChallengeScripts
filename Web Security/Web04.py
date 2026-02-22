import requests
from bs4 import BeautifulSoup

r=requests.get("http://web-04.challs.olicyber.it/users", headers={"accept":"application/xml"})
soup = BeautifulSoup(r.text, "xml")

flag=soup.find('users')

print(flag.string)
import requests
import re

r=requests.get("http://web-04.challs.olicyber.it/users", headers={"accept":"application/xml"})


flag = re.search("^flag*.$}", r.text)
print(flag)
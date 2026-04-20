import requests

r=requests.get("http://web-02.challs.olicyber.it/server-records", params={"id":"flag"})

# Funzoinerebbe pure così mettendo i parametri direttamente nell'url
# r=requests.get("http://web-02.challs.olicyber.it/server-records?id=flag")

print(r.text)
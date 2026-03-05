from base64 import b64decode

s1 = "ZmxhZ3t3NDF0XzF0c19hbGxfYjE="
s2 = 664813035583918006462745898431981286737635929725

n = (s2.bit_length() + 7)//8

print(b64decode(s1).decode('utf-8')+(s2).to_bytes(n,'big').decode('utf-8'))
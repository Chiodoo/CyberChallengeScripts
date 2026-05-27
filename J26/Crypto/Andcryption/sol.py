import os
from hashlib import sha256


a = int.from_bytes(b"c")
b = int.from_bytes(b"c")

print(a & b)
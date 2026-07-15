import string
import os

user_path = "users"
data_path = "polls"
#server_key = b"16_r4ndom_bytes!"
#server_key = os.urandom(16)
server_key = b"16_rAndom_bytes!"

def validate_string(inp, lb=5, ub=64, charset=string.ascii_letters+string.digits):
    if isinstance(inp, str): #controlla che inp sia una stringa
        return all([c in charset for c in inp]) and len(inp) >= lb and len(inp) <= ub #basta che c sia un carattere valido
    elif isinstance(inp, bytes): #controlla che inp sia bytes 
        return all([bytes([c]) in charset.encode() for c in inp]) and len(inp) >= lb and len(inp) <= ub
    return False


def exit_service(*args):
    exit()

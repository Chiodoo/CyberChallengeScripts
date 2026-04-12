from pwn import *
import json

def newRC(s: str):
    ss = s.split(' ')
    HOST,PORT = '',''

    if ss.__len__() == 3:
        HOST=ss[1]
        PORT=ss[2]
    else:
        ss = ss[0].split(':')
        HOST=ss[0]
        PORT=ss[1]
    assert 1 <= int(PORT) <= 65535
    assert ' ' not in HOST

    return remote(HOST,PORT)

def sr(r, args: list[str] | list[bytes] | list[int]=[], 
       indl: bytes=b'> ', outdl: bytes=b': ',
       deb=True, outs=1):
    return sendAndReceive(r=r, args=args, inputDelimiter=indl, outputDelimiter=outdl,debug=deb, expectedOutputs=outs)

def sendAndReceive(r, args: list[str] | list[bytes] | list[int]=[], 
                   inputDelimiter: bytes=b'> ', 
                   outputDelimiter: bytes=b': ',debug=True, expectedOutputs=1) -> str | bytes | list[str] | list[bytes]:
    """
    Interacts with a remote server, by sending, and receiving bytes

    sendAndReceive(r, args: list, inputDelimiter=b'> ', 
        outputDelimiter=b': ',debug=True, expectedOutputs=1)
        
        r : sock
            is the open remote connection with the server
        args : list<any> 
            is a list of arguments to send, if empty, it will
            send a single empty line. (It will convert whatever you 
            throw at it to str, and then to bytes with encode()). 
            It will send all the args before reading the output
        inputDelimiter : bytes 
            are the bytes it waits to read before sending an input. 
            Each input will be sent after one of these,
            one at a time
        outputDelimiter : bytes 
            are the bytes it waits to read before reading a single
            line. If None, it will read newline
        debug : boolean
            whether it should print what it sends and receives
        expectedOutputs : int
            the number of outputs it should read. If 0 it outputs
            an empty list, 1 it outputs a single value, otherwise it 
            will return a list of values
    """

    for arg in args:
        # connSays = r.recvuntil(inputDelimiter,timeout=timeout).decode()
        connSays = r.recvuntil(inputDelimiter).decode()
        if debug : print(connSays)
        # TODO fix bytes arguments (does not work currently)
        if type(arg) != bytes:
            arg = str(arg).encode()
        r.sendline(arg)
        if debug : print(arg)
    
    out: list[str] = []
    for _ in range(expectedOutputs):
        if outputDelimiter is None:
            connSays = r.recvline(timeout=10)
            try:
                connSays = connSays.decode()
            except: pass
            if debug : print(connSays)
            out.append(connSays)
        else:
            # connSays = r.recvuntil(outputDelimiter,timeout=timeout).decode()
            connSays = r.recvuntil(outputDelimiter)
            try:
                connSays = connSays.decode()
            except: pass
            if debug : print(connSays)
            # out.append(r.recvline(timeout=timeout).decode())
            outSays = r.recvline()
            try:
                outSays = outSays.decode()
            except: pass
            out.append(outSays)
            if debug : print(out[-1])

    if expectedOutputs == 1:
        return out.pop()
    return out

## for CryptoHack

def json_recv(rc):
    line = rc.readline()
    print(line)
    return json.loads(line.decode())

def json_send(rc, hsh):
    request = json.dumps(hsh).encode()
    print(request)
    rc.sendline(request)
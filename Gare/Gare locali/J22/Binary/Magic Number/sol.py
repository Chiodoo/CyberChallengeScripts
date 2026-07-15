from pwn import * 

'''
1 --> 0x539 --> int(0x539) --> 1337
2 --> 0x72e6 --> int(0x72e6) --> 2674 = 1337 * 2...

Il mio input viene comparato con 0x16f2456f447 --> int(0x16f2456f447) = 1576862676039

Quindi il magic number sarà: 1576862676039 // 1337 = 1179403647
'''

from .patterns import *

def identify_script(script: bytes) -> str:
    """
    Identifies the type of a Bitcoin scriptPubKey by checking byte patterns.
    """
    length = len(script)

    if (length == 25 and 
        script[0] == OP_DUP and 
        script[1] == OP_HASH160 and 
        script[2] == 0x14 and  
        script[23] == OP_EQUALVERIFY and 
        script[24] == OP_CHECKSIG):
        return TYPE_P2PKH
    
    if (length == 23 and 
        script[0] == OP_HASH160 and 
        script[1] == 0x14 and  
        script[22] == OP_EQUAL):
        return TYPE_P2SH

    if length > 2 and script[0] == OP_0:
        push_size = script[1]

        if length == 22 and push_size == 0x14:
            return TYPE_P2WPKH

        if length == 34 and push_size == 0x20:
            return TYPE_P2WSH

    return TYPE_UNKNOWN

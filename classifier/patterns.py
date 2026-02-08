
# Bitcoin Opcode Constants
OP_0 = 0x00
OP_DUP = 0x76
OP_HASH160 = 0xa9
OP_EQUAL = 0x87
OP_EQUALVERIFY = 0x88
OP_CHECKSIG = 0xac

# Script Type Constants
TYPE_P2PKH = "P2PKH"   # Pay-to-Public-Key-Hash
TYPE_P2SH = "P2SH"     # Pay-to-Script-Hash
TYPE_P2WPKH = "P2WPKH" # Pay-to-Witness-Public-Key-Hash (SegWit)
TYPE_P2WSH = "P2WSH"   # Pay-to-Witness-Script-Hash (SegWit)
TYPE_UNKNOWN = "Unknown / Non-standard"

# Helper for P2PKH script: OP_DUP OP_HASH160 <20 bytes> OP_EQUALVERIFY OP_CHECKSIG
# Length: 1 (DUP) + 1 (HASH160) + 1 (PUSH 20) + 20 + 1 (EQUALVERIFY) + 1 (CHECKSIG) = 25 bytes

# Helper for P2SH script: OP_HASH160 <20 bytes> OP_EQUAL
# Length: 1 (HASH160) + 1 (PUSH 20) + 20 + 1 (EQUAL) = 23 bytes

# Helper for P2WPKH: 0x00 <20 bytes>
# Length: 1 (OP_0) + 1 (PUSH 20) + 20 = 22 bytes

# Helper for P2WSH: 0x00 <32 bytes>
# Length: 1 (OP_0) + 1 (PUSH 32) + 32 = 34 bytes

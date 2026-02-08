
def hex_to_bytes(hex_str: str) -> bytes:
    """Converts a hex string to bytes."""
    try:
        return bytes.fromhex(hex_str.strip())
    except ValueError as e:
        raise ValueError(f"Invalid hex string: {e}")

def read_varint(data: bytes, offset: int) -> tuple[int, int]:
    """
    Reads a Bitcoin VarInt from bytes at a given offset.
    Returns (value, next_offset).
    """
    first_byte = data[offset]
    if first_byte < 0xfd:
        return first_byte, offset + 1
    elif first_byte == 0xfd:
        return int.from_bytes(data[offset+1:offset+3], byteorder='little'), offset + 3
    elif first_byte == 0xfe:
        return int.from_bytes(data[offset+1:offset+5], byteorder='little'), offset + 5
    else:
        return int.from_bytes(data[offset+1:offset+9], byteorder='little'), offset + 9

def extract_outputs_from_tx(tx_bytes: bytes) -> list[bytes]:
    """
    Extracts all output scriptPubKeys from a raw Bitcoin transaction.
    This is a minimal parser that focuses only on finding outputs.
    """
    offset = 4 


    is_segwit = False
    if tx_bytes[offset] == 0x00 and tx_bytes[offset+1] != 0x00:
        is_segwit = True
        offset += 2

 
    input_count, offset = read_varint(tx_bytes, offset)
    for _ in range(input_count):

        offset += 36

        script_sig_len, offset = read_varint(tx_bytes, offset)
        offset += script_sig_len

        offset += 4

    output_count, offset = read_varint(tx_bytes, offset)
    scripts = []
    for _ in range(output_count):

        offset += 8

        script_len, offset = read_varint(tx_bytes, offset)
        scripts.append(tx_bytes[offset:offset+script_len])
        offset += script_len

    return scripts

def int_to_bits(value, bit_length):
    return format(value, f"0{bit_length}b")


def bits_to_int(bit_string):
    return int(bit_string, 2)


def bytes_to_bits(byte_data):
    return "".join(format(byte, "08b") for byte in byte_data)


def bits_to_bytes(bit_string):
    if len(bit_string) % 8 != 0:
        raise ValueError("Bit string len must be multiple of 8")

    bytes_list = []
    for i in range(0, len(bit_string), 8):
        byte_bits = bit_string[i : i + 8]
        bytes_list.append(int(byte_bits, 2))
    return bytes(bytes_list)


def xor_bits(bits1, bits2):
    if len(bits1) != len(bits2):
        raise ValueError("Bits strings must be the same length")

    result = ""
    for b1, b2 in zip(bits1, bits2):
        result += str(int(b1) ^ int(b2))
    return result


def left_rotate_bits(bits, positions):
    positions = positions % len(bits)
    return bits[positions:] + bits[:positions]


def right_rotate_bits(bits, positions):
    positions = positions % len(bits)
    return bits[-positions:] + bits[:-positions]


def split_bits(bite, left_size):
    return bite[:left_size], bite[left_size:]

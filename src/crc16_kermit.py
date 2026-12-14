"""CRC-16/KERMIT frame check sequence used by IEEE 802.15.4.

The 2 byte FCS is appended to each frame low byte first. A frame with a
bad FCS is dropped by the radio, so every injected frame has to carry a
correct checksum.
"""


def crc16_kermit(data: bytes) -> int:
    crc = 0
    for b in data:
        crc ^= b
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0x8408
            else:
                crc >>= 1
    return crc


def fcs_bytes(data: bytes) -> bytes:
    """Return the 2 byte FCS for a frame, low byte first."""
    crc = crc16_kermit(data)
    return bytes([crc & 0xFF, (crc >> 8) & 0xFF])


if __name__ == "__main__":
    # Example MAC header plus payload without the FCS
    frame = bytes([0x61, 0x88, 0x00])
    print(fcs_bytes(frame).hex())

"""
decode_messages.py

Decodifica:
- Un mensaje en hexadecimal (parece hex)
- Un mensaje en base64

Imprime las salidas.
"""
import binascii
import base64

hex_message = (
    "4573746520657320656c20fa6c74696d6f207061736f2c20706f72206661766f722c20616772"
    "6567616d6520616c2068616e676f75743a200d0a0d0a226d617274696e406d656e646f7a6164656c"
    "736f6c61722e636f6d22207061726120736162657220717565206c6c656761737465206120657374"
    "612070617274652e0d0a0d0a477261636961732c20792065737065726f20766572746520706f7220"
    "617175ed212e"
)

b64_message = "U2kgbGxlZ2FzIGhhc3RhIGVzdGEgcGFydGUsIHBvciBmYXZvciwgY29tZW50YW1lbG8gY29uIHVuIG1lbnNhamUu"

def decode_hex(s: str) -> str:
    # limpiamos espacios y saltos si existen
    s_clean = ''.join(s.split())
    try:
        data = binascii.unhexlify(s_clean)
        return data.decode('utf-8', errors='replace')
    except Exception as e:
        return f"[Error decodificando hex: {e}]"

def decode_b64(s: str) -> str:
    try:
        data = base64.b64decode(s)
        return data.decode('utf-8', errors='replace')
    except Exception as e:
        return f"[Error decodificando base64: {e}]"

if __name__ == "__main__":
    print("=== HEX decode ===")
    print(decode_hex(hex_message))
    print("\n=== BASE64 decode ===")
    print(decode_b64(b64_message))

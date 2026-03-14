#!/usr/bin/env python3
"""
Decrypt DQM3 save: read file -> AES-256-CBC decrypt -> raw DEFLATE inflate -> write plain bytes.
Usage: python decrypt_save.py <input_save_file> [output_file]
"""
import sys
import zlib
from pathlib import Path

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

KEY = b"xas1p290,z7g;:.,jafaba1278h4k7zl"
IV = b"hi9mrk48dcsa9abl"


def decrypt_save(encrypted: bytes) -> bytes:
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    compressed = unpad(cipher.decrypt(encrypted), AES.block_size)
    return zlib.decompress(compressed, -15)


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python decrypt_save.py <input_save_file> [output_file]", file=sys.stderr)
        sys.exit(1)
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(src.suffix + ".decrypted")
    if not src.is_file():
        print(f"Not a file: {src}", file=sys.stderr)
        sys.exit(1)
    data = src.read_bytes()
    try:
        plain = decrypt_save(data)
    except Exception as e:
        print(f"Decrypt failed: {e}", file=sys.stderr)
        sys.exit(1)
    dst.write_bytes(plain)
    print(f"Wrote {len(plain)} bytes -> {dst}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Encrypt DQM3 save: read plain -> raw DEFLATE compress -> AES-256-CBC encrypt -> write file.
Usage: python encrypt_save.py <input_plain_file> [output_file]
"""
import sys
import zlib
from pathlib import Path

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

KEY = b"xas1p290,z7g;:.,jafaba1278h4k7zl"
IV = b"hi9mrk48dcsa9abl"


def _raw_deflate(data: bytes) -> bytes:
    compressor = zlib.compressobj(9, zlib.DEFLATED, -15)
    return compressor.compress(data) + compressor.flush()


def encrypt_save(plain: bytes) -> bytes:
    compressed = _raw_deflate(plain)
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    return cipher.encrypt(pad(compressed, AES.block_size))


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python encrypt_save.py <input_plain_file> [output_file]", file=sys.stderr)
        sys.exit(1)
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(src.suffix + ".encrypted")
    if not src.is_file():
        print(f"Not a file: {src}", file=sys.stderr)
        sys.exit(1)
    data = src.read_bytes()
    try:
        encrypted = encrypt_save(data)
    except Exception as e:
        print(f"Encrypt failed: {e}", file=sys.stderr)
        sys.exit(1)
    dst.write_bytes(encrypted)
    print(f"Wrote {len(encrypted)} bytes -> {dst}")


if __name__ == "__main__":
    main()

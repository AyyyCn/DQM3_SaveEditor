# DQM3 save encrypt / decrypt (Python)

Decrypt: file → AES-256-CBC decrypt → raw DEFLATE inflate → plain file.  
Encrypt: plain file → raw DEFLATE compress → AES-256-CBC encrypt → file.

## Setup

```bash
cd scripts
pip install -r requirements.txt
```

## Commands

**Decrypt a save** (writes `save.decrypted` or the path you give):

```bash
python3 decrypt_save.py <input_save_file> [output_file]
```

Examples:

```bash
python3 decrypt_save.py save000.bin
python3 decrypt_save.py save000.bin out.json
```

**Encrypt a decrypted save** (writes `file.encrypted` or the path you give):

```bash
python3 encrypt_save.py <input_plain_file> [output_file]
```

Examples:

```bash
python3 encrypt_save.py save000.bin.decrypted
python3 encrypt_save.py save000.bin.decrypted save000.bin
```

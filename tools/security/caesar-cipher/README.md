# Caesar Cipher

Shift every letter by a fixed amount, keeping upper/lower case and leaving numbers and punctuation alone. `--decode` runs it backwards, and `--brute` prints all 25 possible decodings — a quick way to crack a message, and a reminder of why this is a learning toy, not real encryption.

```bash
python3 tools/security/caesar-cipher/caesar_cipher.py "attack at dawn" --shift 5
python3 tools/security/caesar-cipher/caesar_cipher.py "fxxfhp fy ifbs" --shift 5 --decode
python3 tools/security/caesar-cipher/caesar_cipher.py "khoor zruog" --brute
```

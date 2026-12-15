# Number Base Converter

Convert a number between any two bases from 2 to 36. Output digits use `0-9` then `A-Z`, a leading `-` is kept, and underscores or spaces in the input are ignored, so values like `1_000_000` work as typed.

```bash
python3 tools/data/number-base-converter/base_converter.py 255 --to-base 16
python3 tools/data/number-base-converter/base_converter.py FF --from-base 16 --to-base 2
python3 tools/data/number-base-converter/base_converter.py 1010 --from-base 2
```

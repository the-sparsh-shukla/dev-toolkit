# Color Converter

Convert a color between hex, RGB, and HSL. Input can be `#ff8000`, a short `#f80`, `rgb(255, 128, 0)`, plain `255,128,0`, or an `hsl(30, 100%, 50%)` value, and `--to` picks the output format.

```bash
python3 tools/data/color-converter/color_converter.py "#ff8000" --to hsl
python3 tools/data/color-converter/color_converter.py "255,128,0" --to hex
python3 tools/data/color-converter/color_converter.py "hsl(30, 100%, 50%)" --to rgb
```

#!/usr/bin/env python3
"""Convert colors between hex, RGB, and HSL."""
from __future__ import annotations
import argparse, colorsys, re, sys

def _validate_rgb(r, g, b):
    for v in (r, g, b):
        if not isinstance(v, int) or isinstance(v, bool) or not 0 <= v <= 255: raise ValueError("RGB values must be integers between 0 and 255")
    return (r, g, b)

def parse_hex(color: str) -> tuple[int, int, int]:
    s = color.strip().lstrip("#")
    if len(s) == 3: s = "".join(ch * 2 for ch in s)
    if len(s) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", s): raise ValueError(f"invalid hex color: {color!r}")
    return _validate_rgb(int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))

def rgb_to_hex(r: int, g: int, b: int) -> str:
    r, g, b = _validate_rgb(r, g, b); return f"#{r:02x}{g:02x}{b:02x}"

def rgb_to_hsl(r: int, g: int, b: int) -> tuple[int, int, int]:
    r, g, b = _validate_rgb(r, g, b); h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return (round(h * 360) % 360, round(s * 100), round(l * 100))

def hsl_to_rgb(h: float, s: float, l: float) -> tuple[int, int, int]:
    if not 0 <= s <= 100 or not 0 <= l <= 100: raise ValueError("HSL saturation and lightness must be between 0 and 100")
    rf, gf, bf = colorsys.hls_to_rgb((h % 360) / 360, l / 100, s / 100)
    return (round(rf * 255), round(gf * 255), round(bf * 255))

def parse_color(text: str) -> tuple[int, int, int]:
    s = text.strip()
    low = s.lower()
    if low.startswith("hsl(") and s.endswith(")"):
        parts = [p.strip().rstrip("%") for p in s[4:-1].split(",")]
        if len(parts) != 3: raise ValueError(f"invalid HSL color: {text!r}")
        return hsl_to_rgb(float(parts[0]), float(parts[1]), float(parts[2]))
    if low.startswith("rgb(") and s.endswith(")"):
        parts = [p.strip() for p in s[4:-1].split(",")]
        if len(parts) != 3: raise ValueError(f"invalid RGB color: {text!r}")
        return _validate_rgb(*(int(float(p)) for p in parts))
    if "," in s:
        parts = [p.strip() for p in s.split(",")]
        if len(parts) != 3: raise ValueError(f"invalid RGB color: {text!r}")
        return _validate_rgb(*(int(float(p)) for p in parts))
    return parse_hex(s)

def convert_color(text: str, target: str = "hex") -> str:
    r, g, b = parse_color(text)
    if target == "hex": return rgb_to_hex(r, g, b)
    if target == "rgb": return f"rgb({r}, {g}, {b})"
    if target == "hsl":
        h, s, l = rgb_to_hsl(r, g, b); return f"hsl({h}, {s}%, {l}%)"
    raise ValueError(f"unknown target format: {target}")

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Convert colors between hex, RGB, and HSL.")
    parser.add_argument("color", help="Color as #ff8000, rgb(255, 128, 0), 255,128,0, or hsl(30, 100%%, 50%%)")
    parser.add_argument("--to", default="hex", choices=["hex", "rgb", "hsl"], help="Target format (default: hex)")
    args = parser.parse_args(argv)
    try: print(convert_color(args.color, args.to))
    except ValueError as exc: print(f"error: {exc}", file=sys.stderr); return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

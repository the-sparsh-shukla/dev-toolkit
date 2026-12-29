#!/usr/bin/env python3
"""Convert between common units: length, mass, volume and temperature.

Length, mass and volume go through a base unit (metres, kilograms,
litres) with exact factors. Temperature is handled separately because
its scales are offset, not just scaled (100 C is 212 F, not 180 F).
"""
from __future__ import annotations

import argparse
import sys

# unit -> (category, factor to the category base unit)
UNITS = {
    "mm": ("length", 0.001), "cm": ("length", 0.01), "m": ("length", 1.0),
    "km": ("length", 1000.0), "in": ("length", 0.0254), "ft": ("length", 0.3048),
    "yd": ("length", 0.9144), "mi": ("length", 1609.344),
    "g": ("mass", 0.001), "kg": ("mass", 1.0), "lb": ("mass", 0.45359237),
    "oz": ("mass", 0.028349523125),
    "ml": ("volume", 0.001), "l": ("volume", 1.0), "cup": ("volume", 0.2365882365),
    "pt": ("volume", 0.473176473), "qt": ("volume", 0.946352946), "gal": ("volume", 3.785411784),
}
TEMP_UNITS = {"c", "f", "k"}


def _norm(unit) -> str:
    return str(unit or "").strip().lower()


def convert_temperature(value, from_unit, to_unit) -> float:
    """Convert between Celsius, Fahrenheit and Kelvin."""
    src, dst = _norm(from_unit), _norm(to_unit)
    if src not in TEMP_UNITS or dst not in TEMP_UNITS:
        raise ValueError(f"temperature units are c/f/k, got {from_unit!r} -> {to_unit!r}")
    celsius = {"c": float(value), "f": (float(value) - 32) * 5 / 9, "k": float(value) - 273.15}[src]
    return {"c": celsius, "f": celsius * 9 / 5 + 32, "k": celsius + 273.15}[dst]


def convert(value, from_unit, to_unit) -> float:
    """Convert `value` from one unit to another in the same category."""
    src, dst = _norm(from_unit), _norm(to_unit)
    if src in TEMP_UNITS or dst in TEMP_UNITS:
        return convert_temperature(value, src, dst)
    if src not in UNITS:
        raise ValueError(f"unknown unit: {from_unit!r}")
    if dst not in UNITS:
        raise ValueError(f"unknown unit: {to_unit!r}")
    src_cat, src_factor = UNITS[src]
    dst_cat, dst_factor = UNITS[dst]
    if src_cat != dst_cat:
        raise ValueError(f"cannot convert {src_cat} ({from_unit}) to {dst_cat} ({to_unit})")
    return float(value) * src_factor / dst_factor


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Convert a value between units (length, mass, volume, temperature).")
    p.add_argument("value", type=float, help="Number to convert")
    p.add_argument("from_unit", help="Unit to convert from, e.g. km, kg, l, c")
    p.add_argument("to_unit", help="Unit to convert to, e.g. mi, lb, gal, f")
    args = p.parse_args(argv)
    try:
        result = convert(args.value, args.from_unit, args.to_unit)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    text = f"{result:.10f}".rstrip("0").rstrip(".")
    print(f"{text} {args.to_unit.lower()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

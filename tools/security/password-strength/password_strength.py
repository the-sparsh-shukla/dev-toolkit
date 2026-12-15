#!/usr/bin/env python3
"""Estimate password strength locally: entropy, character mix, and common-password check.

Nothing you type is sent anywhere or stored; the analysis happens entirely on your machine.
Avoid passing a real password as a command-line argument where shell history may keep it;
prefer --stdin for sensitive checks.
"""
from __future__ import annotations
import argparse
import math
import string
import sys

COMMON_PASSWORDS = {
    "password", "password1", "password123", "123456", "1234567", "12345678", "123456789",
    "12345", "123123", "111111", "qwerty", "abc123", "letmein", "admin", "welcome",
    "iloveyou", "football", "monkey", "dragon", "sunshine", "master", "hello", "freedom",
    "whatever", "qazwsx", "trustno1", "starwars", "pokemon", "naruto", "liverpool",
}


def _pool_size(password: str, *, use_symbols: bool = True) -> int:
    pool = 0
    if any(c in string.ascii_lowercase for c in password):
        pool += 26
    if any(c in string.ascii_uppercase for c in password):
        pool += 26
    if any(c in string.digits for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += 32 if use_symbols else 0
    if any(c not in string.ascii_letters + string.digits + string.punctuation for c in password):
        pool += 100
    return pool


def estimate_entropy_bits(password: str) -> float:
    if not password:
        return 0.0
    pool = _pool_size(password)
    if pool == 0:
        return 0.0
    return round(len(password) * math.log2(pool), 1)


def strength_label(entropy_bits: float) -> str:
    if entropy_bits <= 0:
        return "empty"
    if entropy_bits < 28:
        return "very weak"
    if entropy_bits < 36:
        return "weak"
    if entropy_bits < 60:
        return "fair"
    if entropy_bits < 80:
        return "strong"
    return "excellent"


def analyze(password: str) -> dict:
    entropy = estimate_entropy_bits(password)
    return {
        "length": len(password),
        "entropy_bits": entropy,
        "label": strength_label(entropy),
        "is_common": password.lower() in COMMON_PASSWORDS,
        "has_lower": any(c in string.ascii_lowercase for c in password),
        "has_upper": any(c in string.ascii_uppercase for c in password),
        "has_digit": any(c in string.digits for c in password),
        "has_symbol": any(c in string.punctuation for c in password),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a password's strength locally.")
    parser.add_argument("password", nargs="?", help="Password to check (prefer --stdin for real passwords)")
    parser.add_argument("--stdin", action="store_true", help="Read the password from stdin instead")
    args = parser.parse_args(argv)
    if args.stdin:
        password = sys.stdin.readline().rstrip("\n")
    elif args.password is not None:
        password = args.password
    else:
        parser.error("give a password or use --stdin")
    info = analyze(password)
    print(f"Strength: {info['label']} ({info['entropy_bits']} bits of entropy, length {info['length']})")
    print("Character mix: " + ", ".join(name for name, present in [
        ("lowercase", info["has_lower"]), ("uppercase", info["has_upper"]),
        ("digits", info["has_digit"]), ("symbols", info["has_symbol"]),
    ] if present) or "none")
    if info["is_common"]:
        print("Warning: this is a very common password - pick something less guessable.")
    if info["length"] < 12:
        print("Tip: 12+ characters is a good minimum length.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

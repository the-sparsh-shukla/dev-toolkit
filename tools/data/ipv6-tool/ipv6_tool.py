#!/usr/bin/env python3
"""Expand or compress IPv6 addresses and summarise what kind they are.

Expansion writes all eight groups out in full; compression uses the
canonical form (the longest run of zero groups becomes '::'). The
summary flags loopback, link-local, private, multicast and reserved
addresses using the stdlib ipaddress rules.
"""
from __future__ import annotations

import argparse
import ipaddress
import sys


def expand_ipv6(address) -> str:
    """Return the full eight-group form, e.g. '2001:0db8:0000:...:0001'."""
    addr = ipaddress.IPv6Address(str(address).strip())
    return ":".join(f"{int(group, 16):04x}" for group in addr.exploded.split(":"))


def compress_ipv6(address) -> str:
    """Return the canonical compressed form, e.g. '2001:db8::1'."""
    return str(ipaddress.IPv6Address(str(address).strip()))


def summarize_ipv6(address):
    """Return expanded/compressed forms plus category flags for an address."""
    addr = ipaddress.IPv6Address(str(address).strip())
    return {
        "address": str(addr),
        "expanded": expand_ipv6(addr),
        "is_private": addr.is_private,
        "is_global": addr.is_global,
        "is_loopback": addr.is_loopback,
        "is_link_local": addr.is_link_local,
        "is_multicast": addr.is_multicast,
        "is_reserved": addr.is_reserved,
        "is_unspecified": addr.is_unspecified,
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Expand, compress or summarise an IPv6 address.")
    p.add_argument("address", help="IPv6 address, e.g. 2001:db8::1")
    p.add_argument("--mode", choices=["expand", "compress", "info"], default="info",
                   help="What to print (default: info)")
    args = p.parse_args(argv)
    try:
        if args.mode == "expand":
            print(expand_ipv6(args.address))
        elif args.mode == "compress":
            print(compress_ipv6(args.address))
        else:
            info = summarize_ipv6(args.address)
            for key, value in info.items():
                print(f"{key}: {value}")
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

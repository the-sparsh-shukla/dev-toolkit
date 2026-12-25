#!/usr/bin/env python3
"""Show the network details for an IPv4 address in CIDR notation."""
from __future__ import annotations

import argparse
import ipaddress
import json
import sys


def subnet_info(cidr: str) -> dict:
    """Return network details for ``a.b.c.d/prefix`` (a bare IP means /32).

    Host bits in the address are fine — ``192.168.1.10/24`` describes the
    ``192.168.1.0/24`` network. IPv4 only; IPv6 input is rejected.
    """
    raw = str(cidr or "").strip()
    if not raw:
        raise ValueError("empty address")
    if ":" in raw:
        raise ValueError("IPv6 addresses are not supported, give an IPv4 CIDR like 192.168.1.0/24")
    text = raw if "/" in raw else raw + "/32"
    try:
        network = ipaddress.IPv4Network(text, strict=False)
    except ValueError as exc:
        raise ValueError(f"invalid IPv4 CIDR {cidr!r}: {exc}") from exc

    first_ip = int(network.network_address)
    last_ip = int(network.broadcast_address)
    total = network.num_addresses
    if network.prefixlen == 32:
        first_host, last_host, usable = first_ip, last_ip, 1
    elif network.prefixlen == 31:
        # Point-to-point /31 links have no broadcast address to waste (RFC 3021).
        first_host, last_host, usable = first_ip, last_ip, 2
    else:
        first_host, last_host, usable = first_ip + 1, last_ip - 1, total - 2

    return {
        "network": str(network),
        "network_address": str(network.network_address),
        "broadcast": str(network.broadcast_address),
        "netmask": str(network.netmask),
        "wildcard_mask": str(network.hostmask),
        "prefix": network.prefixlen,
        "first_host": str(ipaddress.IPv4Address(first_host)),
        "last_host": str(ipaddress.IPv4Address(last_host)),
        "total_addresses": total,
        "usable_hosts": usable,
    }


def format_info(info: dict) -> str:
    labels = [
        ("network", "Network"), ("network_address", "Network address"), ("broadcast", "Broadcast"),
        ("netmask", "Netmask"), ("wildcard_mask", "Wildcard mask"), ("prefix", "Prefix length"),
        ("first_host", "First host"), ("last_host", "Last host"),
        ("total_addresses", "Total addresses"), ("usable_hosts", "Usable hosts"),
    ]
    return "\n".join(f"{label}: {info[key]}" for key, label in labels)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Show IPv4 subnet details for a CIDR address.")
    parser.add_argument("cidr", help="IPv4 CIDR notation, for example 192.168.1.10/24")
    parser.add_argument("--json", action="store_true", help="Print the details as JSON")
    args = parser.parse_args(argv)
    try:
        info = subnet_info(args.cidr)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(info, indent=2) if args.json else format_info(info))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

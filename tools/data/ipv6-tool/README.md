# IPv6 Tool

Expand an IPv6 address into its full eight groups or compress it back to the canonical `::` form, and summarise what kind of address it is — loopback, link-local, private, multicast, reserved or global. Invalid addresses are rejected by the stdlib parser rather than repaired.

```bash
python3 tools/data/ipv6-tool/ipv6_tool.py ::1 --mode expand
python3 tools/data/ipv6-tool/ipv6_tool.py 2001:0db8:0000:0000:0000:ff00:0042:8329
```

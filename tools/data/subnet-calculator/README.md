# Subnet Calculator

Give it an IPv4 address in CIDR notation and it works out the network, broadcast address, netmask and wildcard mask, plus the first and last usable host. Host bits are fine — `192.168.1.10/24` describes the `192.168.1.0/24` network. A bare IP is treated as a `/32`, `/31` point-to-point links report both addresses as usable, and IPv6 input is rejected with a clear message.

```bash
python3 tools/data/subnet-calculator/subnet_calculator.py 192.168.1.10/24
python3 tools/data/subnet-calculator/subnet_calculator.py 10.0.0.0/30 --json
```

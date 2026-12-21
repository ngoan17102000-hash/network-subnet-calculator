# Network Subnet Calculator

**Python · IPv4 and IPv6 · Offline CIDR planning**

Turn an interface address into a network plan, then preview equal-size subnets. The tool performs address arithmetic locally and sends no traffic.

## Try it

Python 3.9+ with no external dependencies. Run from the project directory.

```sh
python3 subnet.py 192.0.2.70/26 --split 28
python3 subnet.py 2001:db8::1/48 --split 64 --limit 3
python3 -m unittest -v
```

The first command normalizes the interface to **192.0.2.64/26**. Its mask is 255.255.255.192, with 62 usable hosts and broadcast address 192.0.2.127.

| Child network | First host | Last host |
|---|---|---|
| 192.0.2.64/28 | .65 | .78 |
| 192.0.2.80/28 | .81 | .94 |
| 192.0.2.96/28 | .97 | .110 |
| 192.0.2.112/28 | .113 | .126 |

## Why the preview is bounded

Borrowing two bits creates four subnets. Borrowing sixteen creates 65,536. The JSON result reports the full count but consumes at most `--limit` children from the iterator (default 8, range 1–256). A split equal to the parent prefix returns only the parent.

Host counts follow Python's `ipaddress.hosts()` convention. IPv4 /31 and IPv6 /127 include both endpoints. Single-host routes count as one. IPv6 has no broadcast address and normally excludes the subnet-router anycast address from the host count.

For very large IPv6 counts, consume JSON with an arbitrary-precision integer parser such as Python's. JavaScript numbers can lose precision.

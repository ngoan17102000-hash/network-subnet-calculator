"""Inspect an IPv4 or IPv6 interface and preview equal-size child networks."""
import argparse
import json
from ipaddress import ip_interface
from itertools import islice


def plan(cidr, prefix=None, limit=8):
    if "/" not in cidr:
        raise ValueError("specify the prefix, for example 192.0.2.8/26")
    interface = ip_interface(cidr)
    net = interface.network
    if not 1 <= limit <= 256:
        raise ValueError("limit must be between 1 and 256")
    prefix = net.prefixlen if prefix is None else prefix
    if not net.prefixlen <= prefix <= net.max_prefixlen:
        raise ValueError("child prefix must fit inside the parent network")
    # Match ipaddress.hosts(), including point-to-point and single-host links.
    skip_first = int(net.num_addresses > 2)
    skip_last = int(net.version == 4 and net.num_addresses > 2)
    result = dict(network=str(net), address=str(interface.ip), mask=str(net.netmask),
                  addresses=net.num_addresses, hosts=net.num_addresses-skip_first-skip_last,
                  first_host=str(net[skip_first]), last_host=str(net[-1-skip_last]),
                  broadcast=str(net[-1]) if net.version == 4 and skip_last else None)
    if prefix > net.prefixlen:
        children = net.subnets(new_prefix=prefix)
        result["subnet_count"] = 1 << (prefix - net.prefixlen)
        result["preview"] = [str(child) for child in islice(children, limit)]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cidr")
    parser.add_argument("--split", type=int, metavar="PREFIX")
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    try:
        print(json.dumps(plan(args.cidr, args.split, args.limit), indent=2))
    except ValueError as error:
        parser.error(str(error))

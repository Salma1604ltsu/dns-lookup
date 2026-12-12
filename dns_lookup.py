"""Resolve one hostname with the operating system resolver."""
import argparse
import socket


def lookup(name, resolver=socket.getaddrinfo):
    name = name.strip()
    if not name or any(c.isspace() or c in "/:@?#" for c in name):
        raise ValueError("Enter one hostname, without a scheme, path or port.")
    records = resolver(name.encode("idna").decode("ascii"), None, type=socket.SOCK_STREAM)
    return sorted({r[4][0] for r in records})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hostname")
    try:
        for address in lookup(parser.parse_args().hostname):
            print(address)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Lookup failed: {error}\n")

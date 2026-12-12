# DNS Lookup

A single-host Python utility for troubleshooting local name resolution. Uses the system resolver, which can return hosts-file or cached entries as well as DNS answers.

Run `python dns_lookup.py localhost` with Python 3. Each unique IPv4 or IPv6 address appears once. Supply a hostname without a URL scheme or port. A failed lookup returns exit code 1.

Run offline tests with `python -m unittest test_lookup`.

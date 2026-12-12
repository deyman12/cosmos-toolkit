"""Cosmos Toolkit CLI."""
import argparse
import getpass
import sys

from cosmos_toolkit.cosmos import (account_address,
                                   address_variants)

def read_secret():
    return int(getpass.getpass(
        "Secret key (hex, hidden): "), 16)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="cosmos-toolkit")
    parser.add_argument("--hrp",
                        help="single chain prefix, e.g. "
                             "osmo, juno, stars")
    args = parser.parse_args(argv)
    secret = read_secret()
    if args.hrp:
        print(account_address(secret, args.hrp))
    else:
        for chain, address in address_variants(
                secret).items():
            print(f"{chain:12} {address}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

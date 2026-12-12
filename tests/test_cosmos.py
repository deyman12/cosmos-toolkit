import sys
sys.path.insert(0, "src")
from cosmos_toolkit.cosmos import (account_address,
                                   address_variants)


def test_cosmos():
    assert account_address(1).startswith("cosmos1")
    assert account_address(1, "osmo").startswith("osmo1")
    variants = address_variants(1)
    assert len(variants) >= 3


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)

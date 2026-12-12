# Cosmos Toolkit

The same key is a different bech32 address on every Cosmos chain. Derive them all from one secret, or one chain by HRP.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/cosmos-toolkit.git
```

## Usage

```bash
cosmos-toolkit
cosmos-toolkit --hrp osmo
```

## Notes

- Account bytes are RIPEMD160(SHA256(pubkey)); only the human-readable prefix changes between chains.

## License

MIT


# Bitcoin Script Classifier & Analyzer (CLI)

A small, clean, and educational tool to analyze Bitcoin `scriptPubKey` (locking scripts) or raw transactions. This tool identifies common script types and explains the conditions required to spend the locked funds.

## Purpose

Understanding how Bitcoin funds are locked and unlocked is fundamental to mastering the protocol. This tool demonstrates:
- How to parse raw transaction data without external libraries.
- How Bitcoin uses specialized opcodes to define spending conditions.
- The differences between Legacy, SegWit, and Script-Hash based addresses.

## Features

- **Classification**: Matches byte patterns for P2PKH, P2SH, P2WPKH, and P2WSH.
- **Explanation**: Provides human-readable descriptions of what each script does and why it exists.
- **Transaction Support**: Can extract output scripts from a raw Bitcoin hex transaction.
- **Standard Library Only**: Built entirely with Python 3's standard library (no `pip install` required).

## Supported Script Types

1. **P2PKH (Pay-to-Public-Key-Hash)**: The "standard" legacy address starting with `1`.
2. **P2SH (Pay-to-Script-Hash)**: Addresses starting with `3`, used for multisig and wrapped SegWit.
3. **P2WPKH (Pay-to-Witness-Public-Key-Hash)**: Native SegWit (Bech32) for single keys.
4. **P2WSH (Pay-to-Witness-Script-Hash)**: Native SegWit (Bech32) for complex scripts.

## Installation

No installation required. Just ensure you have Python 3.x installed.

## Usage

### Analyze a single ScriptPubKey
```bash
python main.py --script 76a91489700192e291d95304321689b009ee7920f0896488ac
```

### Analyze a Raw Transaction
```bash
python main.py --tx 010000000181b3a0572d366a7b779ee21...00000000
```

## Example Output

```text
Script #0
Raw Hex: 76a91489700192e291d95304321689b009ee7920f0896488ac
Type: P2PKH
Explanation:
- Locks funds to a public key hash (Legacy address starting with 1).
Spending Conditions:
- Requires a valid ECDSA signature and the original public key that hashes to the specified value.
Properties:
- Legacy script type (standardized in 2009)
- Most common historical transaction type
- Highest transaction fees relative to newer types
----------------------------------------
```

## Bitcoin Concepts Demonstrated

- **UTXO Model**: Every output is "locked" by a `scriptPubKey`.
- **Opcodes**: Using `OP_DUP`, `OP_HASH160`, etc., to create logic.
- **SegWit (BIP 141)**: Separation of witness data to fix malleability and lower fees.
- **VarInt Parsing**: Handling Bitcoin's variable-length integer encoding.

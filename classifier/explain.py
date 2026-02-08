
from .patterns import *

EXPLANATIONS = {
    TYPE_P2PKH: {
        "description": "Locks funds to a public key hash (Legacy address starting with 1).",
        "spending_conditions": "Requires a valid ECDSA signature and the original public key that hashes to the specified value.",
        "properties": [
            "Legacy script type (standardized in 2009)",
            "Most common historical transaction type",
            "Highest transaction fees relative to newer types"
        ]
    },
    TYPE_P2SH: {
        "description": "Locks funds to the hash of a script (Nested address starting with 3).",
        "spending_conditions": "Requires providing the 'Redeem Script' that matches the hash, along with whatever conditions that script imposes (e.g., multisig).",
        "properties": [
            "Introduced via BIP 16 in 2012",
            "Allows the sender to not care about complex spending conditions; only the receiver knows them until spending",
            "Often used for Multisig and wrapped SegWit"
        ]
    },
    TYPE_P2WPKH: {
        "description": "Pay-to-Witness-Public-Key-Hash (Native SegWit address starting with bc1q).",
        "spending_conditions": "Similar to P2PKH (needs signature and public key), but these are moved to the 'Witness' field instead of the scriptSig.",
        "properties": [
            "Introduced via BIP 141 in 2017 (SegWit)",
            "Fixes transaction malleability",
            "Significant fee savings due to witness discount"
        ]
    },
    TYPE_P2WSH: {
        "description": "Pay-to-Witness-Script-Hash (Native SegWit address starting with bc1q, but longer).",
        "spending_conditions": "Similar to P2SH, but the 'Witness Script' and its requirements are moved to the Witness field.",
        "properties": [
            "Used for complex spending logic (like multisig) in Native SegWit",
            "Better security (using SHA256 instead of RIPEMD160)",
            "Lower fees for complex scripts compared to P2SH"
        ]
    },
    TYPE_UNKNOWN: {
        "description": "This script does not match any standard Bitcoin template known to this tool.",
        "spending_conditions": "Unknown. It might be a non-standard script, a new opcode feature (like Taproot), or just data (OP_RETURN).",
        "properties": [
            "Likely requires specialized knowledge to spend",
            "Non-standard scripts are often not relayed by miners by default"
        ]
    }
}

def get_explanation(script_type: str) -> dict:
    """Returns the explanation dictionary for a given script type."""
    return EXPLANATIONS.get(script_type, EXPLANATIONS[TYPE_UNKNOWN])

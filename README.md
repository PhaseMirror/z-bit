# Bitcoin Taproot Anchor System

Bitcoin Taproot anchor implementation for Lambda-Proof, providing descriptor-friendly commitment leaves compatible with Bitcoin Core v26+.

## Quick Start

### 1. Install Dependencies

```bash
cd bitcoin
npm install
```

### 2. Run Regtest Script

```bash
# Edit the script to set your keys
export I_XONLY="your_internal_key_hex"
export ADMIN_XONLY="your_admin_key_hex"
export ANCHOR_ROOT_HEX="your_anchor_root_hex"

# Run on regtest
bash scripts/anchor_regtest.sh
```

### 3. Compute Control Block

```bash
# Set environment variables
export I_XONLY="aaaa..."
export ADMIN_XONLY="bbbb..."
export ANCHOR_ROOT_HEX="cccc..."

# Compute control block
npm run compute-control-block
```

## Project Integrity: Certified & Governed

This implementation is governed by the **Phase Mirror Epistemic Framework**. Every architectural decision is tied to an explicit set of assumptions, contradictions, and measurable levers.

### Epistemic Governance
- **Phase Mirror as Epistemic Governor**: We surface hidden assumptions, name contradictions, and convert them into code-visible levers.
- **Assumptions Register**: A live map of active, speculative, and certified betting-points across the stack. See [`docs/PROJECT_INTEGRITY.md`](docs/PROJECT_INTEGRITY.md).
- **Certified Benchmarking**: Performance claims are only "Certified" if backed by PWEH logs and compared against rigorous baseline controls.

### Implementation Status: Phase 1-4 Complete
The Bitcoin ZRSD + PWEH track has achieved full epistemic and engineering integration:
- ✅ **Attestation (PWEH)**: Tamper-evident, hash-chained execution trajectories.
- ✅ **Oracle Feedback**: SHA-256 closeness promoted to an explicit dynamical driver.
- ✅ **Stability Certification**: `StabilityGate` enforcement of contractive bounds.
- ✅ **Verification Pipeline**: Integrated replay and integrity verification tools.

For more details, see the [Implementation Summary](IMPLEMENTATION_SUMMARY.md).

## contents

- **`schemas/`** - JSON Schema definitions (Draft 2020-12) for Receipt, BatchHeader, and AnchorProof
- **`scripts/`** - Automation scripts for regtest and control block computation
- **`examples/`** - Example JSON files demonstrating the schema formats
- **`docs/`** - Comprehensive documentation on Taproot descriptors, hashing, and usage

## Key Features

- ✅ Miniscript-compatible Taproot descriptors
- ✅ Bitcoin Core v26+ support for descriptor import and signing
- ✅ Soft reveal mechanism (prove commitment without spending)
- ✅ Two-leaf tree: commitment + admin refund
- ✅ Regtest-ready with automated scripts
- ✅ JSON Schema validation for all data structures
- ✅ Tagged SHA-256 hashes for domain separation

## Taproot Descriptor Format

```
tr(I_XONLY,{sha256(ANCHOR_ROOT_HEX),and_v(v:older(6),pk(ADMIN_XONLY))})
```

Where:
- `I_XONLY` - Internal key (aggregator hot key)
- `ANCHOR_ROOT_HEX` - 32-byte anchor root (changes per batch)
- `ADMIN_XONLY` - Admin key (cold storage, 6-block timelock)

## Hashing

### Receipt Hash
```
H_r = SHA256(tag("LP/REC/v1") || CBOR(Receipt_without_sig))
```

### Anchor Root
```
anchor_root = TaggedHash("LP/ANCHOR/v1", merkle_root || batch_header_hash)
```

This 32-byte `anchor_root` is committed in the Taproot leaf.

## Epoching Defaults (Regtest)

- **Epoch period**: 10 minutes
- **Min batch**: 100 receipts
- **Max latency**: 60 minutes
- **Finality**: 1 block

## Documentation

See [`docs/README.md`](docs/README.md) for comprehensive documentation including:
- Detailed descriptor explanations
- Complete script usage guides
- Schema specifications
- Hashing algorithm details
- Security considerations
- Troubleshooting
- Production deployment checklist

## Examples

Example JSON files are provided in `examples/`:
- `receipt.example.json` - Sample receipt
- `batchheader.example.json` - Sample batch header
- `anchorproof.example.json` - Sample anchor proof

## Requirements

- Node.js 18+
- Bitcoin Core (for regtest)
- `bitcoin-cli` in PATH
- `jq` for JSON parsing
- `bc` for arithmetic

## References

- [Bitcoin Optech: Descriptors](https://bitcoinops.org/en/topics/output-script-descriptors/)
- [Bitcoin Optech: Taproot](https://bitcoinops.org/en/topics/taproot/)
- [BIP-341: Taproot](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki)
- [BIP-386: tr() Descriptors](https://github.com/bitcoin/bips/blob/master/bip-0386.mediawiki)

## License

UNLICENSED - See repository root LICENSE.txt

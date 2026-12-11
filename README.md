# Ed448 Scalar Inversion (`L - 2`): 485-Op Addition Chain (`439 S + 46 M`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25074433.svg)](https://doi.org/10.5281/zenodo.25074433)

Author: **VerifyHash** (<https://verifyhash.com>)  
Date: 2026

A verified, constant-time Fermat addition chain for inversion modulo the **Ed448 / Curve448 group order** $L$ (RFC 7748, RFC 8032), $x^{-1} \equiv x^{L-2} \pmod L$:

```text
L     = 2^446 - 0x8335dc163bb124b65129c96fde933d8d723a70aadc873d6d54a7bb0d
L - 2 = 0x3fffffffffffffffffffffffffffffffffffffffffffffffffffffff7cca23e9c44edb49aed63690216cc2728dc58f552378c292ab5844f1
```

## Summary

| Method | Operations | `0.8 S + M` |
|---|---:|---:|
| Binary square-and-multiply | 773 = 445 S + 328 M | 684.00 |
| [mmcloughlin/addchain](https://github.com/mmcloughlin/addchain) v0.4.0 | 504 = 442 S + 62 M | 415.60 |
| **This chain** | **485 = 439 S + 46 M** | **397.20** |

19 operations shorter than addchain v0.4.0, with fewer squarings (−3) and fewer multiplications (−16), so it is cheaper at every S/M cost ratio. Since 10 December 2026 this chain is listed for Ed448 scalar inversion at [additionchains.com](https://additionchains.com/LargeChains.html). The length is not proved optimal.

Ed448 signatures (RFC 8032) do not invert scalars. The chain is for protocols that need a constant-time inverse modulo $L$ (for example blinding, threshold or VRF-style constructions over Ed448 / decaf448).

## Files

- `ed448_scalar_inv_439s_46m.acc` — the chain in addchain-style notation
- `chain_steps.txt` — explicit 485-step chain (`v[k] = v[i] + v[j]`)
- `ed448-scalar-inverse-485.txt` — all 486 values `v[0] = 1 … v[485] = L - 2`, in computation order (not sorted)
- `verify.py` — zero-dependency Python 3 verifier

## Verification

```bash
python3 verify.py
```

Rebuilds the chain from 1, checks that it ends at exactly `L - 2` with 439 squarings and 46 multiplications, and checks 100 random modular inverses.

## Cite

VerifyHash (2026). *Ed448 scalar inversion (L - 2): a 485-operation addition chain (439 S + 46 M).* Zenodo. <https://doi.org/10.5281/zenodo.25074433>

## License

MIT — Copyright (c) 2026 VerifyHash (https://verifyhash.com).

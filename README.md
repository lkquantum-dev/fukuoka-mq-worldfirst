# Fukuoka MQ Challenge — Type III (`n = 40, m = 80, Seed = 0`) World Record Verification & Commitment Reveal

[![Official Hall of Fame](https://img.shields.io/badge/Fukuoka%20MQ%20Hall%20of%20Fame-Type%20III%20n%3D40%20Rank%20%231-brightgreen)](https://www.mqchallenge.org/details/details_III_20261217.html)

This repository archives the official challenge instance, independently verified solution, pre-publication cryptographic timestamp commitment and full preimage reveal, and standalone verifier for the **Fukuoka MQ Challenge — Type III ($\mathbb{F}_{31}, n = 40, m = 80, \text{Seed} = 0$)** World Record solved by **LKQ PQC Hunter** (`Beijing Langkong Quantum Technology Co., Ltd.`).

- **Official Hall of Fame Listing (Rank #1)**: https://www.mqchallenge.org/details/details_III_20261217.html
- **Fukuoka MQ Challenge Front Page**: https://www.mqchallenge.org/ (`2026/12/17 — Type III of n=40 and m=80 was solved by Rui Liu.`)

## Repository Contents

- `solution_n40.txt`: Verified solution vector $v \in \mathbb{F}_{31}^{40}$ (`0 / 80` nonzero residual equations).
- `COMMITMENT-REVEAL.md`: Full post-listing disclosure of the exact pre-publication salted SHA-256 commitment preimage and one-line verification commands.
- `PUBLIC-COMMITMENT.md`: Original pre-publication cryptographic timestamp record (`CommitHash = 833e41a44478b5503ef83d87ca3f85c6a80fcadad8af766085d43b8c50ae1b02`), algorithm/hardware summary, and measured runtime (`29.2 hours`).
- `challenge-3-40-0.txt`: Official Fukuoka MQ Challenge Type III `n = 40, m = 80, Seed = 0` file (`SHA-256: bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e`).
- `verify_mq_type3.py`: Standalone Python 3 zero-dependency verifier.

## Quick Verification

### 1. Verify the Solution (`0 / 80` Residual Equations)

```bash
python3 verify_mq_type3.py challenge-3-40-0.txt solution_n40.txt
```

Expected output:
```text
Challenge : challenge-3-40-0.txt
ChalSHA256: bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e
Params    : Type III (GF(31)), n=40, m=80, Seed=0
Residual  : 0 / 80 nonzero equations
STATUS    : PASS
```

### 2. Verify the Pre-Publication SHA-256 Commitment

```bash
printf '%s' 'Fukuoka-MQ-TypeIII-n40-m80-seed0|chal_sha256=bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e|answer=[25, 24, 16, 17, 21, 20, 23, 1, 24, 13, 3, 23, 5, 5, 14, 13, 27, 27, 15, 5, 15, 25, 11, 28, 13, 8, 11, 27, 29, 0, 23, 30, 9, 24, 21, 18, 22, 11, 25, 3]|salt=a6dc1b30293ce673f9fe84b1f56824e045ab65d21c86b9648d14bfde52043040' | shasum -a 256
```

Matches the pre-publication commitment recorded in commit `0f61ca2` and the official Fukuoka MQ submission:
```text
833e41a44478b5503ef83d87ca3f85c6a80fcadad8af766085d43b8c50ae1b02
```

## Author, Tooling & Code Availability

- **Participant**: Rui Liu
- **Affiliation**: Beijing Langkong Quantum Technology Co., Ltd.
- **Tool**: **LKQ PQC Hunter** (`pqc-hunter`)
- **Code Policy**: The challenge instance, verified solution, commitment preimage, and independent Python verifier are publicly released for full third-party auditability. The proprietary CUDA solver source code remains closed-source.

# Fukuoka MQ Challenge — Type III (`n = 40, m = 80, Seed = 0`) World Record Commitment

This repository records the cryptographic timestamp commitment, official challenge file, and independent verifier for solving the **Fukuoka MQ Challenge — Type III ($\mathbb{F}_{31}, n = 40, m = 80, \text{Seed} = 0$)** instance (`challenge-3-40-0.txt`) using **LKQ PQC Hunter** (`pqc-hunter` / `hpc/mq-gf31`).

## Contents

- `PUBLIC-COMMITMENT.md`: Salted SHA-256 commitment hash (`833e41a44478b5503ef83d87ca3f85c6a80fcadad8af766085d43b8c50ae1b02`), **LKQ PQC Hunter** algorithm summary, hardware specification, and measured timings (zero raw answer values or salt disclosed prior to official Hall of Fame listing).
- `challenge-3-40-0.txt`: Official Fukuoka MQ Challenge Type III `n = 40, m = 80, Seed = 0` file (`SHA-256: bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e`).
- `verify_mq_type3.py`: Standalone Python 3 zero-dependency verifier (`python3 verify_mq_type3.py challenge-3-40-0.txt <solution.txt>`).

## Author & Tooling

- **Participant**: Rui Liu
- **Affiliation**: Beijing Langkong Quantum Technology Co., Ltd.
- **Tool**: **LKQ PQC Hunter** (`pqc-hunter`, custom CUDA INT8 Tensor Core Matrix-Free XL + Software-ECC Block Wiedemann & Multi-GPU 2-Prime NTT Half-GCD engine)

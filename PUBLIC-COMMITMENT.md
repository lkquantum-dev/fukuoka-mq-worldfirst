# Cryptographic Timestamp Commitment — Fukuoka MQ Challenge Type III (`n = 40, m = 80, Seed = 0`)

> **Notice (Anti-Front-Running):** This document publishes **only** the salted SHA-256 commitment hash of our verified solution prior to official Fukuoka MQ Challenge Hall of Fame publication. Neither the solution vector nor the 256-bit random salt is included here. Once the official Hall of Fame entry is published, the exact preimage will be disclosed so anyone can independently verify both `SHA-256(preimage) == CommitHash` and `0 / 80` residual equations via `verify_mq_type3.py`.

## Record Summary

| Field | Value |
|---|---|
| **Challenge** | Fukuoka MQ Challenge — **Type III** ($\mathbb{F}_{31}$, $n = 40$, $m = 80$, Seed `0`) |
| **Official File** | `challenge-3-40-0.txt` |
| **Challenge SHA-256** | `bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e` |
| **Participant** | Rui Liu |
| **Affiliation** | Beijing Langkong Quantum Technology Co., Ltd. |
| **Tool** | **LKQ PQC Hunter** (`pqc-hunter`, `hpc/mq-gf31`) |
| **Completion Time (UTC)** | `2026-12-16T16:42Z` (verified `2026-12-16T17:06Z`) |
| **Independent Residual Check** | `0 / 80` nonzero equations (`STATUS : PASS`) |
| **Salted Solution Commitment (SHA-256)** | `833e41a44478b5503ef83d87ca3f85c6a80fcadad8af766085d43b8c50ae1b02` |

## Preimage Specification (For Post-Publication Reveal)

```text
Fukuoka-MQ-TypeIII-n40-m80-seed0|chal_sha256=bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e|answer=[v_1, ..., v_40]|salt=<64-hex-chars>
```

## Algorithm & Hardware Overview

- **Algorithm**: Hybrid $k = 1$ Matrix-Free XL ($D = 7$, $n_{\text{eff}} = 39$, $m = 80$, $N = \binom{46}{7} = 53,524,680$ monomials, affine Hilbert surplus $= -365,560 < 0$) + F5 Koszul Syzygy Pruning ($R_{\text{F5}} = 63,400,322$) + Custom INT8 Tensor Core (`mma.sync.m16n8k32.s8`) Block Wiedemann with Software Reed-Solomon ECC ($b_{\text{local}} = 256 \to b_{\text{out}} = 254$, $m_L = 512$, $L = 315,600$) + Multi-GPU 2-Prime NTT / 3-Limb INT8 Tensor Core PM-Basis Half-GCD with AVX-512BW Base RREF and Freivalds CPU-NTT Verification + Sorted Parallel Zero-Eval Extraction.
- **Hardware**: 8× NVIDIA GeForce RTX 4090 (48 GB) + Dual Intel Xeon Gold 6530 (128 threads), 1.0 TiB ECC DDR5 RAM.
- **Measured Runtime**: ~29.2 hours end-to-end wall-clock (Wave 1: 8 concurrent guesses in parallel on 8 GPUs — ~24.6 h BW1 + ~4.1 h BW2 on 2 GPUs + 3.22 s Zero-Eval; zero ECC rollbacks and zero Freivalds retries; minimal generator degree strictly verified at $\lfloor N / 254 \rfloor = 210,727$).

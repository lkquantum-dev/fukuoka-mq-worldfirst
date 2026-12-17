# Cryptographic Timestamp Commitment — Fukuoka MQ Challenge Type III (`n = 40, m = 80, Seed = 0`)

> **Status — OFFICIALLY VERIFIED & LISTED IN HALL OF FAME (2026-12-17):**
> Our solution has been independently verified by the Fukuoka MQ Challenge Team and listed as **Rank #1** in the official Type III Hall of Fame:
> **https://www.mqchallenge.org/details/details_III_20261217.html**
>
> The full commitment preimage and verified solution vector are now disclosed in [`COMMITMENT-REVEAL.md`](./COMMITMENT-REVEAL.md) and [`solution_n40.txt`](./solution_n40.txt).

## Record Summary

| Field | Value |
|---|---|
| **Challenge** | Fukuoka MQ Challenge — **Type III** ($\mathbb{F}_{31}$, $n = 40$, $m = 80$, Seed `0`) |
| **Official Hall of Fame Details** | https://www.mqchallenge.org/details/details_III_20261217.html |
| **Official File** | `challenge-3-40-0.txt` |
| **Challenge SHA-256** | `bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e` |
| **Participant** | Rui Liu |
| **Affiliation** | Beijing Langkong Quantum Technology Co., Ltd. |
| **Tool** | **LKQ PQC Hunter** (`pqc-hunter`) |
| **Completion Time (UTC)** | `2026-12-16T16:42Z` (verified `2026-12-16T17:06Z`) |
| **Hall of Fame Publication Date** | `2026-12-17` |
| **Independent Residual Check** | `0 / 80` nonzero equations (`STATUS : PASS`) |
| **Salted Solution Commitment (SHA-256)** | `833e41a44478b5503ef83d87ca3f85c6a80fcadad8af766085d43b8c50ae1b02` |

## Preimage Specification (Verified in `COMMITMENT-REVEAL.md`)

```text
Fukuoka-MQ-TypeIII-n40-m80-seed0|chal_sha256=bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e|answer=[v_1, ..., v_40]|salt=<64-hex-chars>
```

## High-Level Algorithm & Hardware Overview (Matches Official Hall of Fame Record)

- **Algorithm**: Hybrid $k = 1$ Matrix-Free XL ($D = 7$, $n_{\text{eff}} = 39$, $m = 80$, $N = \binom{46}{7} = 53,524,680$ monomials, affine Hilbert surplus $= -365,560 < 0$) + F5 Koszul Syzygy Pruning ($R_{\text{F5}} = 63,400,322$) + INT8 Tensor Core Block Wiedemann with Software RS-ECC ($b = 256 \to 254$, $m_L = 512$, $L = 315,600$) + Multi-GPU 2-Prime NTT 3-Limb TC Half-GCD with AVX-512BW Base RREF and CPU-NTT Freivalds Verification + Sorted Parallel Zero-Eval.
- **Hardware**: 8× NVIDIA GeForce RTX 4090 (48 GB) + Dual Intel Xeon Gold 6530 (128 threads), 1.0 TiB ECC DDR5 RAM.
- **Measured Runtime**: `29.2 hours` end-to-end wall-clock (Wave 1: 8 concurrent guesses in parallel on 8 GPUs — `24.57 h` BW1 + `4.10 h` BW2 on 2 GPUs + `3.22 s` Zero-Eval; zero ECC rollbacks and zero Freivalds retries; minimal generator degree $\delta_{\min} = \lfloor N / 254 \rfloor = 210,727$).

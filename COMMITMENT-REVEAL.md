# Post-Listing Commitment Preimage Reveal — Fukuoka MQ Challenge Type III (`n = 40, m = 80, Seed = 0`)

Following official verification and Rank #1 Hall of Fame publication by the Fukuoka MQ Challenge Team on **2026-12-17** ([official record](https://www.mqchallenge.org/details/details_III_20261217.html)), we disclose the exact solution vector and 256-bit salt corresponding to the pre-publication SHA-256 commitment recorded in commit `0f61ca2` and our official submission notes.

## Official Record

- **Hall of Fame Details**: https://www.mqchallenge.org/details/details_III_20261217.html
- **Participant**: Rui Liu (`Beijing Langkong Quantum Technology Co., Ltd.`)
- **Tool**: **LKQ PQC Hunter** (`pqc-hunter`)
- **Challenge**: `challenge-3-40-0.txt` (`Type III, GF(31), n = 40, m = 80, Seed = 0`)
- **Challenge SHA-256**: `bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e`
- **Verification Timestamp**: `2026-12-16T17:06:32Z` (`2026-12-17T01:06:32+08:00`)

## Verified Solution Vector (`solution_n40.txt`)

```text
[25, 24, 16, 17, 21, 20, 23, 1, 24, 13, 3, 23, 5, 5, 14, 13, 27, 27, 15, 5, 15, 25, 11, 28, 13, 8, 11, 27, 29, 0, 23, 30, 9, 24, 21, 18, 22, 11, 25, 3]
```

## Commitment Verification

- **Pre-Publication Commitment (SHA-256)**:
  ```text
  833e41a44478b5503ef83d87ca3f85c6a80fcadad8af766085d43b8c50ae1b02
  ```
- **256-bit Random Salt**:
  ```text
  a6dc1b30293ce673f9fe84b1f56824e045ab65d21c86b9648d14bfde52043040
  ```
- **Exact UTF-8 Preimage (no trailing newline)**:
  ```text
  Fukuoka-MQ-TypeIII-n40-m80-seed0|chal_sha256=bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e|answer=[25, 24, 16, 17, 21, 20, 23, 1, 24, 13, 3, 23, 5, 5, 14, 13, 27, 27, 15, 5, 15, 25, 11, 28, 13, 8, 11, 27, 29, 0, 23, 30, 9, 24, 21, 18, 22, 11, 25, 3]|salt=a6dc1b30293ce673f9fe84b1f56824e045ab65d21c86b9648d14bfde52043040
  ```

### Independent Verification Commands

```bash
# 1. Verify all 80 quadratic equations over GF(31) evaluate to 0
python3 verify_mq_type3.py challenge-3-40-0.txt solution_n40.txt

# 2. Verify SHA-256(preimage) == pre-publication commitment hash
python3 -c '
import hashlib
p = "Fukuoka-MQ-TypeIII-n40-m80-seed0|chal_sha256=bd3731a17f967faae98de6fe3d45243ded40de611ec4e8c31a075ceb6b10ac8e|answer=[25, 24, 16, 17, 21, 20, 23, 1, 24, 13, 3, 23, 5, 5, 14, 13, 27, 27, 15, 5, 15, 25, 11, 28, 13, 8, 11, 27, 29, 0, 23, 30, 9, 24, 21, 18, 22, 11, 25, 3]|salt=a6dc1b30293ce673f9fe84b1f56824e045ab65d21c86b9648d14bfde52043040"
h = hashlib.sha256(p.encode()).hexdigest()
print(h)
assert h == "833e41a44478b5503ef83d87ca3f85c6a80fcadad8af766085d43b8c50ae1b02"
print("COMMITMENT MATCH: PASS")
'
```

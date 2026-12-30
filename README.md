# Exact Treewidth and Pathwidth of Long Generalized Petersen Graphs

For every integer $k \ge 2$ and every integer $n \ge 2k^2 + k + 1$, the generalized Petersen graph $P(n, k)$ satisfies

$$\operatorname{tw}(P(n, k)) = \operatorname{pw}(P(n, k)) = 2k + 2.$$

This resolves the unit-width interval of Wang, Cao, Lv, and Lu (*Electronic Journal of Combinatorics* 33(1), P1.7, January 9, 2026, Theorem 5, DOI `10.37236/12892`), who proved that

$$2k + 1 \le \operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2 \quad \text{for } n \ge 8(2k + 2)^2.$$

## Contribution and Attribution

- **Prior upper bound.** The upper bound $\operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2$ is prior work: it appears in Theorem 5 of Wang, Cao, Lv, and Lu (2026) for $n \ge 8(2k + 2)^2$, and holds for all $n > 2k$ via $\operatorname{tw}(G) \le \operatorname{pw}(G) \le Z(G) \le 2k + 2$ using the zero forcing bound of Alameda et al. (*Special Matrices* 6(1), 2018, 56-67, Theorem 2.2). We include a self-contained prefix path decomposition of width $2k + 2$ for completeness and for machine-checkable certificates.
- **New lower bound and threshold ($k \ge 2$).** The new contribution is the matching lower bound $\operatorname{tw}(P(n, k)) \ge 2k + 2$ for all $k \ge 2$ and $n \ge 2k^2 + k + 1$, constructed via a monotone haven of order $2k + 3$. This sharpens the sufficient threshold from $n \ge 8(2k + 2)^2$ (leading term $32k^2$) to $n \ge 2k^2 + k + 1$ (leading term $2k^2$) and yields the immediate pathwidth corollary $\operatorname{pw}(P(n, k)) = 2k + 2$ on the same range.
- **Classical $k = 1$ calibration.** The prism case $\operatorname{tw}(P(n, 1)) = 4$ for $n \ge 5$ is classical: the pentagonal prism $P(5, 1)$ is a forbidden minor for partial 3-trees (Arnborg, Proskurowski, and Corneil, *Discrete Mathematics* 80(1), 1990, 1-19, DOI `10.1016/0012-365X(90)90292-P`), and longer prisms contract to it. Novelty is restricted strictly to $k \ge 2$; $P(5, 1)$ is included strictly as a calibration control alongside the Petersen graph $P(5, 2)$ ($\operatorname{tw} = 4$).
- **Threshold sharpness.** The sufficient bound $n \ge 2k^2 + k + 1$ is not optimal at $k = 2$: direct verification in [verifier/check_p9_p10.py](verifier/check_p9_p10.py) establishes $\operatorname{tw}(P(9, 2)) = 5$ and $\operatorname{tw}(P(10, 2)) = 6$ (the dodecahedral graph), so the exact stabilization threshold at $k = 2$ is $n = 10$ rather than $11$. Since $\operatorname{tw} \le Z$, any valid treewidth stabilization threshold $N_k^{\operatorname{tw}}$ satisfies $N_k^{\operatorname{tw}} \ge N_k^{Z} \ge k^2 - k + 2$ (Kim, Kim, and Lee, `arXiv:2611.13244v2`, Proposition 5.5), so $2k^2 + k + 1$ has the right quadratic order within a factor of roughly 2.
- **Zero forcing relation.** Because $\operatorname{tw}(G) \le \operatorname{pw}(G) \le Z(G) \le 2k + 2$, our theorem implies $Z(P(n, k)) = 2k + 2$ for $k \ge 2$ and $n \ge 2k^2 + k + 1$. That zero forcing value itself is already known, with a sharper zero forcing threshold $n \ge 2k^2 + 1$ proved by Krishnan, Ma, and Zhang (`arXiv:2610.24059v2`, 2 December 2026) and $n \ge 2k^2 + k + 1$ proved by Kim, Kim, and Lee (*Stabilization of zero forcing numbers of finite quotients of periodic graphs*, `arXiv:2611.13244v2`, 25 November 2026). See also the companion zero forcing threshold release by Lyle (2026, `doi:10.5281/zenodo.25787632`).

![Two gaps and the exceptional deletion case in P(22, 3)](figures/diagnostic.png)

## Repository Layout

| Path | Description |
|---|---|
| [paper/summary.md](paper/summary.md) | Executive theorem statement, published comparisons, and verification summary |
| [paper/proof.md](paper/proof.md) | Complete self-contained mathematical proof of $\operatorname{tw}(P(n, k)) = \operatorname{pw}(P(n, k)) = 2k + 2$ |
| [paper/prior_art.md](paper/prior_art.md) | Literature audit, citation graph disclosure, and zero forcing comparisons |
| [paper/format.md](paper/format.md) | Reproduction guide and ASCII certificate specification |
| [data/dead_end_ledger.csv](data/dead_end_ledger.csv) | Complete ledger of all verified instances, controls, sharpness checks, and negative/abandoned checks |
| [certificates/](certificates/) | 42 accepted certificates (`control.cert`, 41 `proofs/P*_*.cert.gz`) plus mutated `negative.cert` |
| [verifier/solve.cpp](verifier/solve.cpp) | C++20 certificate generator (exact subset DP for $P(5, 2)$; reverse pair elimination and haven routes for the family) |
| [verifier/verify.py](verifier/verify.py) | Standalone Python 3.9+ certificate validator (standard library only, survives `python3 -O`) |
| [verifier/audit.py](verifier/audit.py) | Exhaustive literal bitmask haven audit on $P(5, 1)$ and $P(11, 2)$ plus mutation rejection tests |
| [verifier/check_p9_p10.py](verifier/check_p9_p10.py) | Standalone exact verification of $\operatorname{tw}(P(9, 2)) = 5$ and $\operatorname{tw}(P(10, 2)) = 6$ |
| [verifier/reproduce.sh](verifier/reproduce.sh) | End-to-end driver rebuilding, regenerating, and verifying all certificates and audits |
| [figures/figure.py](figures/figure.py) | Generator for [figures/diagnostic.png](figures/diagnostic.png) from the verified $P(22, 3)$ certificate |
| [SHA256SUMS.txt](SHA256SUMS.txt) | SHA-256 manifest covering all repository artifacts |

## Quick Verification

Verify all existing certificates, literal haven audits, mutation tests, and the $P(9, 2)$ / $P(10, 2)$ sharpness check end to end (requires Bash, a C++20 compiler, `gzip`, and Python 3.9+ with no external packages):

```bash
./verifier/reproduce.sh
```

Verify individual artifacts directly without recompiling:

```bash
python3 verifier/verify.py certificates/proofs/P2592_8.cert.gz 2592 8 18
python3 verifier/audit.py
python3 verifier/check_p9_p10.py
shasum -a 256 -c SHA256SUMS.txt
```

## License and Attribution

Released under the [MIT License](LICENSE). Author: Wayde Lyle (ORCID `0009-0002-3379-4540`, Independent, Isle of Man).

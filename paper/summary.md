# Exact Treewidth and Pathwidth of Long Generalized Petersen Graphs

## Main Result

For every integer $k \ge 2$ and every integer $n \ge 2k^2 + k + 1$,

$$\operatorname{tw}(P(n, k)) = \operatorname{pw}(P(n, k)) = 2k + 2.$$

This closes the unit-width interval of [Wang, Cao, Lv, and Lu, Theorem 5](https://doi.org/10.37236/12892) (*Electronic Journal of Combinatorics* 33(1), P1.7, January 9, 2026), who proved that

$$2k + 1 \le \operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2 \quad \text{for } n \ge 8(2k + 2)^2.$$

### Scope, Attribution, and Sharpness

- **Novelty restricted to $k \ge 2$.** The lower bound $\operatorname{tw}(P(n, k)) \ge 2k + 2$ for $k \ge 2$ and the sharper quadratic threshold $n \ge 2k^2 + k + 1$ (reducing the leading term from $32k^2$ in $8(2k + 2)^2$ to $2k^2$) are the new contributions. Combining the lower bound with the prior pathwidth upper bound yields the immediate corollary $\operatorname{pw}(P(n, k)) = 2k + 2$ on the same range.
- **Prior upper bound.** The upper bound $\operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2$ is prior work: it is established on $n \ge 8(2k + 2)^2$ by Wang, Cao, Lv, and Lu (2026, Theorem 5), and for every $n > 2k$ via $\operatorname{tw} \le \operatorname{pw} \le Z \le 2k + 2$ from the zero forcing upper bound of Alameda et al. (*Special Matrices* 6(1), 2018, 56-67, Theorem 2.2).
- **Classical $k = 1$ calibration.** The prism case $\operatorname{tw}(P(n, 1)) = 4$ for $n \ge 5$ is classical: the pentagonal prism $P(5, 1)$ is a forbidden minor for partial 3-trees (Arnborg, Proskurowski, and Corneil, *Discrete Mathematics* 80(1), 1990, 1-19, DOI `10.1016/0012-365X(90)90292-P`), and longer prisms contract to it. Accordingly, $P(5, 1)$ is used strictly as a calibration control alongside $P(5, 2)$ ($\operatorname{tw} = 4$).
- **Threshold sharpness.** The sufficient bound $n \ge 2k^2 + k + 1$ is not best possible at $k = 2$. Exact verification in [verifier/check_p9_p10.py](../verifier/check_p9_p10.py) establishes $\operatorname{tw}(P(9, 2)) = 5$ and $\operatorname{tw}(P(10, 2)) = 6$ (the dodecahedral graph), proving that the exact threshold for $k = 2$ is $n = 10$ rather than $11$. In general, since $\operatorname{tw} \le Z$, any valid treewidth stabilization threshold satisfies $N_k^{\operatorname{tw}} \ge N_k^{Z} \ge k^2 - k + 2$ (Kim, Kim, and Lee, [arXiv:2611.13244v2](https://arxiv.org/abs/2611.13244), Proposition 5.5), so $2k^2 + k + 1$ matches the optimal quadratic order up to a constant factor of at most roughly 2.
- **Zero forcing consequence and comparators.** Via $\operatorname{tw}(G) \le \operatorname{pw}(G) \le Z(G) \le 2k + 2$, our theorem implies $Z(P(n, k)) = 2k + 2$ on $n \ge 2k^2 + k + 1$. The zero forcing value itself is already known: Krishnan, Ma, and Zhang ([arXiv:2610.24059v2](https://arxiv.org/abs/2610.24059), 2 December 2026) prove $Z(P(n, k)) = 2k + 2$ for $k \ge 2$ and $n \ge 2k^2 + 1$, improving on $n \ge 2k^2 + k + 1$ in Kim, Kim, and Lee (*Stabilization of zero forcing numbers of finite quotients of periodic graphs*, [arXiv:2611.13244v2](https://arxiv.org/abs/2611.13244), 25 November 2026). See also [Lyle (2026)](https://doi.org/10.5281/zenodo.25787632) for related zero forcing stabilization thresholds on generalized Petersen graphs.
- **Priority disclosure.** See [paper/prior_art.md](prior_art.md) for the full literature audit. The only identified citing article of Wang et al. (2026) is Krupnik, Sason, and Berman (*On the Transitivity of Gilbert Graphs and their Complements*, DOI `10.1007/s00373-026-03063-3`, `arXiv:2603.21627`); a second OpenAlex citation entry remained unresolved due to HTTP 429 rate limiting.

## Direct Published Comparisons

Each row uses $n = 8(2k + 2)^2$, the smallest $n$ covered by Theorem 5 of Wang, Cao, Lv, and Lu (2026) (also [Theorem 1.5 in arXiv:2403.12549v3](https://arxiv.org/pdf/2403.12549v3#page=3)). The graph $P(n, k)$ has $2n$ vertices.

| $n$ | $k$ | Published interval (tw and pw) | Exact tw and pw | Haven order | Certificate |
|---:|---:|---:|---:|---:|---|
| 288 | 2 | [5, 6] | 6 | 7 | [P(288, 2)](../certificates/proofs/P288_2.cert.gz) |
| 512 | 3 | [7, 8] | 8 | 9 | [P(512, 3)](../certificates/proofs/P512_3.cert.gz) |
| 800 | 4 | [9, 10] | 10 | 11 | [P(800, 4)](../certificates/proofs/P800_4.cert.gz) |
| 1152 | 5 | [11, 12] | 12 | 13 | [P(1152, 5)](../certificates/proofs/P1152_5.cert.gz) |
| 1568 | 6 | [13, 14] | 14 | 15 | [P(1568, 6)](../certificates/proofs/P1568_6.cert.gz) |
| 2048 | 7 | [15, 16] | 16 | 17 | [P(2048, 7)](../certificates/proofs/P2048_7.cert.gz) |
| 2592 | 8 | [17, 18] | 18 | 19 | [P(2592, 8)](../certificates/proofs/P2592_8.cert.gz) |

## Proof Idea

Take both layers on each run of $k$ consecutive cyclic indices as a connected block. Between any two disjoint intact blocks there are $k$ inner routes and $1$ outer route on each side of the cycle, yielding $2k + 2$ routes with pairwise disjoint interiors. With at most $2k + 1$ vertex deletions, at least one block survives and all intact blocks lie in a single connected component. At exactly $2k + 2$ deletions, if any block survives we select the component of the lexicographically first intact block. The only delicate case occurs when every block is hit (possible only for $2k^2 + k + 1 \le n \le 2k^2 + 2k$): the $2k + 2$ deletions occupy distinct cyclic positions whose gaps have length at most $k$ and total shortfall from $k$ at most $k - 1$, forcing the induced subgraph on all unmarked positions to remain nonempty and connected, and forcing it to meet every intact block of every immediate predecessor. The resulting monotone haven of order $2k + 3$ rules out any tree decomposition of bag size at most $2k + 2$. A prefix path decomposition achieves bag size $2k + 3$ (width $2k + 2$). Full details are in [paper/proof.md](proof.md).

![Two gaps and the exceptional deletion case](../figures/diagnostic.png)

## Verification Summary

The C++20 generator ([verifier/solve.cpp](../verifier/solve.cpp)) uses exact subset dynamic programming and a bramble on the known Petersen control $P(5, 2)$ ([Harvey and Wood](https://arxiv.org/pdf/1310.5400#page=2)). For the infinite family and the classical $P(5, 1)$ calibration control, it constructs reverse pair elimination bags, explicit interior-disjoint routes, and symmetry-reduced anchored all-hit markings. The standalone Python validator ([verifier/verify.py](../verifier/verify.py)) shares no generator code and survives `python3 -O`. Across all 42 accepted certificates it validates 22,192 bags, 76,834 routes, and 88,399 anchored all-hit patterns. Beyond the 7 comparison rows and the 2 calibration controls ($P(5, 2)$ and $P(5, 1)$), the remaining 33 finite instances cover $n \in [2k^2 + k + 1, 2k^2 + 2k + 1]$ for $k = 2, \dots, 7$; these serve as finite witnesses of the general theorem, with no separate priority claim assigned to individual finite instances.

An early proof draft imposed a stronger requirement that every block meet the unmarked core; two adjacent marks in $P(11, 2)$ refute that extra condition, so the corrected proof checks blocks intact after undoing a single deletion. This dead end is recorded in [data/dead_end_ledger.csv](../data/dead_end_ledger.csv).

Two independent exhaustive literal audits run with zero symmetry reductions:
- [verifier/audit.py](../verifier/audit.py) exhaustively checks every vertex deletion set through size $4$ on the classical control $P(5, 1)$ ($386$ sets, $1,300$ inclusions) and through size $6$ on $P(11, 2)$ ($110,056$ sets, $613,712$ inclusions, $704$ all-hit sets), plus 4 targeted corruption rejections.
- [verifier/check_p9_p10.py](../verifier/check_p9_p10.py) directly verifies $\operatorname{tw}(P(9, 2)) = 5$ ($18$ bags, $12,616$ deletion sets, $57,852$ inclusions) and $\operatorname{tw}(P(10, 2)) = 6$ ($20$ bags, $60,460$ deletion sets, $333,280$ inclusions), confirming that $n = 10$ is the exact threshold at $k = 2$.

A negative control ([certificates/negative.cert](../certificates/negative.cert)) mutates a single vertex ID in one bag of [certificates/control.cert](../certificates/control.cert), preserving bag cardinality and edge coverage while breaking running intersection on vertex 4.

## Reproduce

Run `./verifier/reproduce.sh` from the repository root. See [paper/format.md](format.md) for exact commands and the ASCII certificate specification.

# Prior Art, Citation Graph, and Related Work Audit

## Primary Published Baseline

[Wang, Cao, Lv, and Lu, *Electronic Journal of Combinatorics* 33(1), P1.7, January 9, 2026](https://doi.org/10.37236/12892) (*Treewidth of Generalized Hamming Graph, Bipartite Kneser Graph and Generalized Petersen Graph*) state in Theorem 5 (page 3) that for $n \ge 8(2k + 2)^2$,

$$2k + 1 \le \operatorname{tw}(G_{n, k}) \le \operatorname{pw}(G_{n, k}) \le 2k + 2.$$

The same interval appears as Theorem 1.5 in the preprint [arXiv:2403.12549v3](https://arxiv.org/pdf/2403.12549v3#page=3). The published PDF (SHA-256 `df3ce1c962fa75991281e804d175ba59934e4372043ed6d1293e24d869a54383`) was inspected directly alongside the preprint. Section 2 defines width as maximum bag size minus one. (The penultimate line of the Section 5 construction writes $2k + 3$ for the bag cardinality; Theorem 5 itself uses width $2k + 2$.) Relabeling cyclic indices from $1, \dots, n$ to $0, \dots, n - 1$ preserves all three edge types. The paper states no conjecture or smaller-$n$ threshold deciding which endpoint of $[2k + 1, 2k + 2]$ is attained.

### Attribution Split

- **Upper bound ($\operatorname{tw} \le \operatorname{pw} \le 2k + 2$): prior work.** Established by Wang, Cao, Lv, and Lu (2026, Theorem 5) on $n \ge 8(2k + 2)^2$, and valid for every $n > 2k$ via $\operatorname{tw}(G) \le \operatorname{pw}(G) \le Z(G) \le 2k + 2$ using Theorem 2.2 of Alameda, Curl, Grez, Hogben, Kingston, Schulte, Young, and Young (*Families of graphs with maximum nullity equal to zero-forcing number*, *Special Matrices* 6(1), 2018, 56-67).
- **Classical $k = 1$ case ($\operatorname{tw}(P(n, 1)) = 4$ for $n \ge 5$): prior work.** The pentagonal prism $P(5, 1)$ is one of the forbidden minors for partial 3-trees (graphs of treewidth at most 3), proved by Arnborg, Proskurowski, and Corneil (*Forbidden minors characterization of partial 3-trees*, *Discrete Mathematics* 80(1), 1990, 1-19, DOI [10.1016/0012-365X(90)90292-P](https://doi.org/10.1016/0012-365X(90)90292-P)). Every prism $P(n, 1)$ with $n \ge 5$ contracts to $P(5, 1)$, so $\operatorname{tw}(P(n, 1)) = 4$ for all $n \ge 5$ (whereas $\operatorname{tw}(P(3, 1)) = \operatorname{tw}(P(4, 1)) = 3$). Novelty in the present work is restricted strictly to $k \ge 2$, and $P(5, 1)$ is included only as a calibration control.
- **Lower bound and quadratic threshold ($k \ge 2, n \ge 2k^2 + k + 1$): new contribution.** No prior source was located that proves $\operatorname{tw}(P(n, k)) = 2k + 2$ for $k \ge 2$, nor $\operatorname{tw}(P(n, k)) \ge 2k + 2$ on $n \ge 2k^2 + k + 1$. Combined with the prior pathwidth upper bound, this also resolves $\operatorname{pw}(P(n, k)) = 2k + 2$ on the same range.

## Zero Forcing Literature and Threshold Comparison

Several recent works analyze the zero forcing number $Z(P(n, k))$, which satisfies $\operatorname{tw}(G) \le \operatorname{pw}(G) \le Z(G)$:

1. **Krishnan, Ma, and Zhang ([arXiv:2610.24059v2](https://arxiv.org/abs/2610.24059), 2 December 2026)** prove that $Z(P(n, k)) = 2k + 2$ for every $k \ge 2$ and $n \ge 2k^2 + 1$. This is the sharpest known general threshold for zero forcing, improving on $2k^2 + k + 1$. The paper does not establish treewidth or pathwidth lower bounds.
2. **Kim, Kim, and Lee ([arXiv:2611.13244v2](https://arxiv.org/abs/2611.13244), 25 November 2026)** (*Stabilization of zero forcing numbers of finite quotients of periodic graphs*) prove that $Z(P(n, k)) = 2k + 2$ for $n \ge 2k^2 + k + 1$, and prove in Proposition 5.5 that the least zero forcing stabilization threshold $N_k^Z$ satisfies $N_k^Z \ge k^2 - k + 2$. Neither version of `arXiv:2611.13244` studies $\operatorname{tw}(P(n, k))$, pathwidth, havens, or brambles.
3. **Lyle (2026, `zero-forcing-stabilization-thresholds`, DOI [10.5281/zenodo.25787632](https://doi.org/10.5281/zenodo.25787632))** studies exact zero forcing stabilization thresholds on generalized Petersen graphs (including $P(n, 6)$) building on `arXiv:2610.24059v2`. It concerns zero forcing rather than treewidth or pathwidth, and is cross-cited here via $\operatorname{tw} \le \operatorname{pw} \le Z$.

Two consequences follow directly from $\operatorname{tw}(G) \le \operatorname{pw}(G) \le Z(G) \le 2k + 2$:
- A lower bound on $Z(P(n, k))$ cannot imply a lower bound on $\operatorname{tw}(P(n, k))$, because the inequality points in the opposite direction.
- Conversely, our theorem $\operatorname{tw}(P(n, k)) = 2k + 2$ implies $Z(P(n, k)) = 2k + 2$ for all $k \ge 2$ and $n \ge 2k^2 + k + 1$ (giving an independent treewidth-based derivation of the known zero forcing value on that range), and implies that any valid treewidth stabilization threshold $N_k^{\operatorname{tw}}$ satisfies $N_k^{\operatorname{tw}} \ge N_k^Z \ge k^2 - k + 2$.

## Threshold Sharpness at $k = 2$

Our general bound $n \ge 2k^2 + k + 1$ yields $n \ge 11$ at $k = 2$, which is not optimal. Exact verification in [verifier/check_p9_p10.py](../verifier/check_p9_p10.py) establishes $\operatorname{tw}(P(9, 2)) = 5$ and $\operatorname{tw}(P(10, 2)) = 6$ (the dodecahedral graph). Combined with our theorem for $n \ge 11$, the exact stabilization threshold at $k = 2$ is $n = 10$.

## Citation Graph of Wang, Cao, Lv, and Lu (2026)

Citation indexes were checked for DOI `10.37236/12892` and preprint `arXiv:2403.12549`:

| Source | Count / Finding |
|---|---|
| Semantic Scholar (DOI and arXiv ID) | 1 citer: Krupnik, Sason, and Berman, *On the Transitivity of Gilbert Graphs and their Complements*, DOI [10.1007/s00373-026-03063-3](https://doi.org/10.1007/s00373-026-03063-3) (`arXiv:2603.21627`). Inspected directly; cites Wang et al. as reference 28 and contains no treewidth result for $P(n, k)$. |
| Crossref | Citation count 1. |
| ResearchGate | 1 citer (the same Gilbert graphs article). |
| OpenCitations and DataCite | 0 citing entries returned. |
| OpenAlex (`W7119683568`) | Reported citation count 2, but the citing-works endpoint returned HTTP 429 (rate limit exhausted). **The second OpenAlex citation entry remains unresolved.** |

## Related Width Benchmarks Screened

| Source | Screening Outcome |
|---|---|
| [PACE Challenge archive](https://pacechallenge.org/past/) and [2017 treewidth track](https://pacechallenge.org/2017/treewidth/) | Treewidth ran in 2016 and 2017; no 2022-2026 treewidth track or generalized Petersen benchmark table. |
| [Bodlaender and Koster I](https://www.sciencedirect.com/science/article/pii/S0890540109000947), [II](https://ics-archive.science.uu.nl/research/techreps/repo/CS-2010/2010-022.pdf) | General upper and lower bound techniques; no exact $P(n, k)$ family theorem. |
| [Harvey and Wood (2014)](https://arxiv.org/pdf/1310.5400#page=2) | Exact Kneser graph treewidth; gives $\operatorname{tw}(K(5, 2)) = \operatorname{tw}(P(5, 2)) = 4$, used here as the calibration control. |
| [Chandran and Kavitha (2006)](https://www.sciencedirect.com/science/article/pii/S0012365X05006102), [Gima et al.](https://arxiv.org/abs/2605.21015) | Hypercubes and square tori; distinct graph families. |
| arXiv (`math.CO`, `cs.DM`), Crossref, DataCite, HAL, OEIS, Zenodo, MathWorld, GitHub | Targeted queries for treewidth, pathwidth, haven, bramble, helicopter cops, vertex separation, and generalized Petersen graphs returned no theorem proving $\operatorname{tw}(P(n, k)) = 2k + 2$ for $k \ge 2$. |

## Search Coverage Limits

Citation and venue checks do not prove global priority or exclude unindexed, paywalled, or unpublished manuscripts. In particular, the second OpenAlex citation record for `W7119683568` could not be retrieved due to HTTP 429 rate limiting, and Google Scholar returned anti-bot challenges that were not bypassed.

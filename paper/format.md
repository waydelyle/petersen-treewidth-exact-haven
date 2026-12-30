# Reproduction and Certificate Format

## Reproducing All Checks

From the repository root, run:

```bash
./verifier/reproduce.sh
```

Requirements: Bash, a C++20 compiler (`c++` or `$CXX`), `gzip`, and Python 3.9 or later. No network access or third-party Python packages are needed for certificate generation or verification. The driver compiles `verifier/solve.cpp` to a temporary binary (deleted on exit), regenerates all 42 accepted certificates and the negative control, validates every instance with externally supplied $(n, k, \operatorname{tw})$, runs the literal bitmask haven audit and corruption tests (`verifier/audit.py`), and runs the exact threshold-sharpness check on $P(9, 2)$ and $P(10, 2)$ (`verifier/check_p9_p10.py`). All Python checks also survive `python3 -O`.

To verify the largest saved certificate without recompiling:

```bash
python3 verifier/verify.py certificates/proofs/P2592_8.cert.gz 2592 8 18
```

To verify the $k = 2$ sharpness boundary directly:

```bash
python3 verifier/check_p9_p10.py
```

To build and verify a single custom instance (for example $P(22, 3)$):

```bash
c++ -std=c++20 -O3 verifier/solve.cpp -o ./gptw_solve
./gptw_solve 22 3 | gzip -n > example.cert.gz
python3 verifier/verify.py example.cert.gz 22 3 8
rm -f ./gptw_solve example.cert.gz
```

To regenerate `figures/diagnostic.png` (requires Pillow and Arial or DejaVu Sans; output is $2400 \times 1540$ pixels at 300 dpi):

```bash
python3 figures/figure.py
```

The generator targets the proved range ($k \ge 2, n \ge 2k^2 + k + 1$), the classical prism calibration range ($k = 1, n \ge 5$), and the Petersen control $P(5, 2)$. Input guards cap $n \le 10000$ and $k \le 100$. Uncompressed route output scales quadratically in $n$, and the all-hit exception list grows combinatorially near the lower boundary $n = 2k^2 + k + 1$.

## ASCII Certificate Specification

- **Header and elimination order.** Line 1 is `GPTW n k t`. Line 2 is a permutation of all $2n$ vertex IDs in elimination order. Outer vertex $v_i$ has ID $i \in [0, n - 1]$; inner vertex $u_i$ has ID $n + i \in [n, 2n - 1]$.
- **Tree decomposition bags.** Each of the next $2n$ lines gives `parent v_a v_b ...` for elimination step $i \in [0, 2n - 1]$. Only the final bag has `parent = -1`. The independent validator checks rooted tree structure, bag cardinality $\max |B| = t + 1$, vertex and edge coverage, connected occurrence subtrees (running intersection), and independently replays elimination by propagating residual cliques.
- **Bramble witness ($P(5, 2)$ control).** A line `BRAMBLE m` precedes $m$ lines of vertex IDs. The validator checks that each member induces a nonempty connected subgraph, that every pair of members touches (intersects or shares an edge), and that no subset of size $t$ hits every member.
- **Haven witness (family and $P(5, 1)$ calibration control).** A line `HAVEN` precedes records `D d` for every integer $d$ from $k$ through $\lfloor n / 2 \rfloor$. Each record has $t$ following lines, each listing a simple path between $B(0)$ and $B(d)$ (either direction allowed) with interior disjoint from $B(0) \cup B(d)$ and from all other route interiors at distance $d$. Overlapping blocks require no record. The final section begins with `HITS`, followed by every sorted list of $t$ marked cyclic indices starting at $0$ that hits all $n$ blocks. An empty `HITS` section is valid only when $n > tk$ (no all-hit marking exists).
- **Interpretation.** The compressed haven certificate encodes the monotone haven of [paper/proof.md](proof.md). Anchored `HITS` rows list every all-hit marking containing index $0$; the validator enumerates all such markings independently by extending reachable marked positions (while the generator partitions gap deficits), checks connectivity of the unmarked core after discarding both layers at all marks, and verifies that every block with at most one mark intersects the unmarked core.
- **Exactness.** No heuristic search, floating-point arithmetic, or unverified solver assertions are used anywhere in generation or validation.

# Exact Treewidth and Pathwidth of Long Generalized Petersen Graphs

## Theorem

**Theorem.** For all integers $k \ge 2$ and $n \ge 2k^2 + k + 1$, the generalized Petersen graph $P(n, k)$ has treewidth and pathwidth

$$\operatorname{tw}(P(n, k)) = \operatorname{pw}(P(n, k)) = 2k + 2.$$

**Remarks on scope, prior work, and sharpness.**

1. **Novelty scope ($k \ge 2$).** The lower bound $\operatorname{tw}(P(n, k)) \ge 2k + 2$ for $k \ge 2$ and the sufficient range $n \ge 2k^2 + k + 1$ are the new contributions. Combining this lower bound with the known pathwidth upper bound immediately gives $\operatorname{pw}(P(n, k)) = 2k + 2$ for all $k \ge 2$ and $n \ge 2k^2 + k + 1$.
2. **Prior upper bound.** The upper bound $\operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2$ is prior work: it is part of Theorem 5 of [Wang, Cao, Lv, and Lu (2026)](https://doi.org/10.37236/12892) ($2k + 1 \le \operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2$ for $n \ge 8(2k + 2)^2$), and holds for all $n > 2k$ via $\operatorname{tw}(G) \le \operatorname{pw}(G) \le Z(G) \le 2k + 2$ from the zero forcing upper bound of Alameda et al. (*Special Matrices* 6(1), 2018, 56-67, Theorem 2.2). A self-contained prefix path decomposition of width $2k + 2$ is included below for completeness and certificate generation.
3. **Classical $k = 1$ calibration.** The same haven argument also yields $\operatorname{tw}(P(n, 1)) = \operatorname{pw}(P(n, 1)) = 4$ for $n \ge 5$, where no all-blocks-hit case can occur because $n \ge 5 > 4 = 4 \cdot 1$. This $k = 1$ prism value is classical: the pentagonal prism $P(5, 1)$ is a forbidden minor for partial 3-trees (Arnborg, Proskurowski, and Corneil, *Discrete Mathematics* 80(1), 1990, 1-19, DOI `10.1016/0012-365X(90)90292-P`), and every $P(n, 1)$ with $n \ge 5$ contracts to $P(5, 1)$. In our verification suite, $P(5, 1)$ is treated strictly as a calibration control.
4. **Threshold sharpness.** The sufficient condition $n \ge 2k^2 + k + 1$ is not optimal at $k = 2$: direct verification ([verifier/check_p9_p10.py](../verifier/check_p9_p10.py)) proves $\operatorname{tw}(P(9, 2)) = 5$ and $\operatorname{tw}(P(10, 2)) = 6$ (the dodecahedral graph), so the exact stabilization threshold at $k = 2$ is $n = 10$ rather than $11$. Because $\operatorname{tw}(G) \le Z(G)$, any valid treewidth stabilization threshold $N_k^{\operatorname{tw}}$ satisfies $N_k^{\operatorname{tw}} \ge N_k^{Z} \ge k^2 - k + 2$ (Kim, Kim, and Lee, `arXiv:2611.13244v2`, Proposition 5.5), showing that $2k^2 + k + 1$ has the correct quadratic order within a factor of roughly 2.
5. **Zero forcing corollary.** From $\operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le Z(P(n, k)) \le 2k + 2$, the theorem implies $Z(P(n, k)) = 2k + 2$ for $k \ge 2$ and $n \ge 2k^2 + k + 1$. This zero forcing equality is already known, with a sharper threshold $n \ge 2k^2 + 1$ proved by Krishnan, Ma, and Zhang (`arXiv:2610.24059v2`, 2 December 2026).

## Conventions

Use indices modulo $n$, with outer cycle vertices $v_0, \dots, v_{n-1}$, inner vertices $u_0, \dots, u_{n-1}$, and edges $v_i v_{i+1}$, $u_i u_{i+k}$, and $v_i u_i$. For $k \ge 2$ and $n \ge 2k^2 + k + 1$ (as well as the calibration case $k = 1, n \ge 5$), we have $2k < n$ and inner cycle length $n / \gcd(n, k) \ge 3$, so $P(n, k)$ is simple, undirected, 3-regular, and has $2n$ vertices. The width of a tree or path decomposition is the maximum bag cardinality minus one. These match the conventions in Section 2 and Theorem 5 of [Wang, Cao, Lv, and Lu (2026)](https://doi.org/10.37236/12892). Put $t = 2k + 2$.

## Upper Bound (Pathwidth and Treewidth at Most $2k + 2$)

As noted above, $\operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2$ is prior work (Wang, Cao, Lv, and Lu 2026, Theorem 5; Alameda et al. 2018, Theorem 2.2 via $\operatorname{tw} \le \operatorname{pw} \le Z$). For completeness, we record an elementary path decomposition of width $2k + 2$ valid for all $n > 2k$.

List the vertices as $v_0, u_0, v_1, u_1, \dots, v_{n-1}, u_{n-1}$. For each vertex in this order, take a bag consisting of that vertex together with all earlier vertices that have a neighbor at or after it in the list. Join consecutive bags to form a path. Every vertex appears on the contiguous interval of bags from its introduction through its last later neighbor, and every edge is covered at the bag of its later endpoint.

In any prefix of this list, the outer vertices with a neighbor outside the prefix can only be the first and last outer vertices of the prefix (which includes the single unmatched spoke when the prefix ends at $v_m$). For inner vertices, the prefix contains an initial interval of indices $0, \dots, m - 1$ (or $0, \dots, m$) together with all corresponding outer vertices. Only the first $k$ and last $k$ inner indices of that interval can have an inner neighbor outside it. Overlaps only decrease the count. Thus at most $2 + 2k = t$ earlier vertices appear in any bag, so every bag has cardinality at most $t + 1 = 2k + 3$. This gives $\operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2$. In the machine-checkable certificates, the upper witness is represented equivalently by elimination in reverse list order with explicit fill bags.

## Lower Bound via a Monotone Haven ($k \ge 2, n \ge 2k^2 + k + 1$)

For each set $S \subseteq V(P(n, k))$ of at most $t$ deleted vertices, we specify a nonempty connected component $H(S)$ of $G - S$ satisfying the monotonicity property $H(S) \subseteq H(T)$ whenever $T \subseteq S$. We include a direct tree decomposition proof below so that the conclusion does not depend on external haven conventions.

Define the block $B(a)$ at cyclic start index $a \in \mathbb{Z}_n$ to be both layers on the $k$ consecutive positions $a, a + 1, \dots, a + k - 1 \pmod n$:

$$B(a) = \{v_{a+j}, u_{a+j} : 0 \le j < k\}.$$

Each block is connected by its outer path and spokes. Call $B(a)$ intact in $G - S$ if $B(a) \cap S = \emptyset$. Each deleted vertex lies at a unique cyclic index and therefore spoils exactly $k$ of the $n$ blocks. Because $n \ge 2k^2 + k + 1 = (t - 1)k + 1 > (t - 1)k$, any set $S$ with $|S| \le t - 1$ hits at most $(t - 1)k < n$ blocks, leaving at least one intact block. (In the classical calibration range $k = 1, n \ge 5$, we likewise have $n > 3 = (t - 1)k$.)

### Connectivity Below the Top Level ($|S| < t$)

We show that all intact blocks lie in the same connected component of $G - S$ whenever $|S| < t$. Overlapping blocks already share vertices. For two disjoint intact blocks, rotate cyclic indices so that their index intervals are $[0, k - 1]$ and $[d, d + k - 1]$, where $k \le d \le n - k$.

First consider the open gap $[k, d - 1]$ running from the first block to the second. Form the outer path $v_{k-1}, v_k, \dots, v_d$, and for each $0 \le i < k$, form the inner path starting at $u_i$ and stepping repeatedly by $+k$ in the unwrapped interval until the first index at least $d$, which lands in $[d, d + k - 1]$. The interiors of these $k$ inner paths lie in $[k, d - 1]$ and have distinct residues modulo $k$, so they are pairwise disjoint. Next apply the same construction across the complementary open gap $[d + k, n - 1]$ from the second block toward the first block at unwrapped indices $[n, n + k - 1]$, reducing indices modulo $n$ only after constructing the paths. Since the unwrapped span of any such path is at most $(n + k - 1) - d \le n - 1 < n$, reducing modulo $n$ introduces no self-intersection.

Because the two open gaps are disjoint and outer and inner vertices are distinct, this produces $2(k + 1) = t$ paths between the two intact blocks with pairwise disjoint interiors outside both blocks. Endpoints may coincide inside an intact block, which is harmless since all vertices of both blocks survive. Any path with empty interior provides a direct edge between the two blocks; otherwise, fewer than $t$ deletions must miss at least one of the $t$ interior-disjoint paths. This argument requires no divisibility assumption on $n$.

### Haven Assignment When an Intact Block Exists

- For $|S| < t$, let $H(S)$ be the unique connected component of $G - S$ containing all intact blocks.
- For $|S| = t$ with at least one intact block, let $H(S)$ be the component of $G - S$ containing the intact block with smallest start index in $\{0, \dots, n - 1\}$.

In either case, for every proper subset $T \subsetneq S$, we have $|T| < t$ and the chosen intact block remains intact in $G - T$, so it lies in $H(T)$. Connectedness of $H(S)$ in $G - T$ then gives $H(S) \subseteq H(T)$.

### Top-Level All-Blocks-Hit Case ($|S| = t$)

All blocks are hit only when $|S| = t$ and $n \le tk = 2k^2 + 2k$. (This case requires $k \ge 2$; in the classical calibration range $k = 1, n \ge 5$, we have $n > 4 = tk$.) Because $t - 1$ cyclic positions hit at most $(t - 1)k < n$ blocks, the $t$ vertices of $S$ must occupy $t$ distinct cyclic positions. Call these $t$ cyclic positions the marks of $S$, and let $U \subseteq \mathbb{Z}_n$ be the set of unmarked cyclic positions. Notice $|U| = n - t \ge (2k + 1)(k - 1) \ge 5$ for $k \ge 2$, so the subgraph $G_U$ induced by both layers on $U$ is nonempty.

Discard both vertices at every mark, even if only one layer was deleted. We show that $G_U$ is connected. In cyclic order around $\mathbb{Z}_n$, let $g_0, \dots, g_{t-1}$ be the distances from each mark to the next. Each gap satisfies $1 \le g_i \le k$, for otherwise a block of $k$ consecutive positions would be unmarked and intact. Define the gap deficits $e_i = k - g_i \ge 0$. Then

$$\sum_{i=0}^{t-1} e_i = tk - n \le tk - ((t - 1)k + 1) = k - 1.$$

Each gap of length $g_i \ge 2$ contains $g_i - 1 \ge 1$ consecutive unmarked positions, which induce a connected run $R_i$ in $G_U$ via outer edges and spokes. Across a mark separating consecutive gaps $g_{i-1}$ and $g_i$, an inner edge of step $k$ connects $R_{i-1}$ to $R_i$ whenever $g_{i-1} + g_i \ge k + 2$: since $g_{i-1}, g_i \le k$, both runs are nonempty ($g_{i-1} - 1 \ge 1$ and $g_i - 1 \ge 1$) and the achievable distances $a + b$ with $1 \le a \le g_{i-1} - 1$ and $1 \le b \le g_i - 1$ cover $[2, g_{i-1} + g_i - 2]$, which contains $k$ (since $k \ge 2$).

Failure of this sufficient bridge condition requires $g_{i-1} + g_i \le k + 1$, equivalently $e_{i-1} + e_i \ge k - 1$. Because $\sum_j e_j \le k - 1$, all deficit must be concentrated in this pair, forcing $e_{i-1} + e_i = k - 1$ and $e_j = 0$ for all $j \notin \{i - 1, i\}$. Two cases arise:

1. **All runs are nonempty ($e_j \le k - 2$ for every $j$).** Then failure at mark $i$ requires $e_{i-1} \ge 1$ and $e_i \ge 1$. Because $t = 2k + 2 \ge 6 \ge 3$, no other cyclic adjacent pair contains both $i - 1$ and $i$. Hence at most one edge of the $t$-cycle of runs can fail, leaving $G_U$ connected.
2. **Some gap has length $1$ ($e_0 = k - 1$).** That gap consumes the entire deficit $k - 1$, so every other gap has length $g_j = k \ge 2$. Every pair of consecutive nonempty runs then satisfies $g_{j-1} + g_j = 2k \ge k + 2$, linking all $t - 1 \ge 5$ nonempty runs into a connected chain.

In both cases $G_U$ is nonempty and connected. Define $H(S)$ to be the connected component of $G - S$ containing $G_U$.

To verify monotonicity, take any $x \in S$ and consider the immediate predecessor $S \setminus \{x\}$. Since $|S \setminus \{x\}| = t - 1$, some block $B$ is intact in $G - (S \setminus \{x\})$, and hence $B \subseteq H(S \setminus \{x\})$. Because $B$ is disjoint from $S \setminus \{x\}$, the only mark of $S$ that can lie in $B$ is the cyclic position of $x$. Thus $B$ contains at least $k - 1 \ge 1$ unmarked positions, so $B$ intersects $G_U \subseteq H(S)$. Since $H(S)$ is connected in $G - (S \setminus \{x\})$ and meets $H(S \setminus \{x\})$, we obtain $H(S) \subseteq H(S \setminus \{x\})$. Transitivity then gives $H(S) \subseteq H(T)$ for all $T \subseteq S$. (When $k = 2$, a block containing two marks need not meet $G_U$, which is why the proof checks only blocks intact at an immediate predecessor.)

### Why a Monotone Haven of Order $t + 1$ Forces $\operatorname{tw}(G) \ge t$

Suppose for contradiction that $G = P(n, k)$ admits a finite tree decomposition $(T, \{X_a\}_{a \in V(T)})$ of width at most $t - 1$, so $|X_a| \le t$ for every $a \in V(T)$. Because $G$ is nonempty and connected, $T$ is nonempty. For each node $a \in V(T)$, every vertex $v \in V(H(X_a))$ occurs on a nonempty connected subtree $T_v$ of $T$ that avoids $a$, and adjacent vertices share at least one bag; hence $T_{H(X_a)} = \bigcup_{v \in V(H(X_a))} T_v$ is a nonempty connected subtree of $T$ avoiding $a$. In particular, $T$ cannot be a single vertex, and $T_{H(X_a)}$ lies entirely in a unique component of $T - a$. Direct an arrow from $a$ to its neighbor in that component.

Following arrows in the finite tree $T$ must eventually repeat a node; because $T$ is acyclic, the only possible directed cycle has length $2$, yielding adjacent tree nodes $a, b \in V(T)$ pointing to each other. Let $Z = X_a \cap X_b$. Since $|Z| \le t$ and $Z \subseteq X_a, X_b$, haven monotonicity gives $H(X_a) \subseteq H(Z)$ and $H(X_b) \subseteq H(Z)$. Let $T_a$ and $T_b$ be the two components of $T - ab$ containing $a$ and $b$, respectively. The arrow $a \to b$ places $T_{H(X_a)}$, and therefore part of $T_{H(Z)}$, inside $T_b$; symmetrically, $b \to a$ places part of $T_{H(Z)}$ inside $T_a$. However, $V(H(Z))$ is disjoint from $Z = X_a \cap X_b$, so no vertex $v \in V(H(Z))$ can belong to both $X_a$ and $X_b$. By running intersection, each individual subtree $T_v$ ($v \in V(H(Z))$) lies wholly in $T_a$ or wholly in $T_b$. Since $H(Z)$ is connected and meets both sides, some edge $uv$ of $H(Z)$ has $T_u \subseteq T_a$ and $T_v \subseteq T_b$, contradicting that $u$ and $v$ must share a bag.

Hence $\operatorname{tw}(P(n, k)) \ge t = 2k + 2$. Combined with $\operatorname{tw}(P(n, k)) \le \operatorname{pw}(P(n, k)) \le 2k + 2$, this completes the proof of the theorem. $\square$

## What the Computation Certifies

For each finite instance, the independent validator ([verifier/verify.py](../verifier/verify.py)) checks the upper witness directly (tree structure, vertex coverage, edge coverage, running intersection, bag size, and independent elimination replay). For the lower witness, it verifies the cyclic translation automorphism, every disjoint block distance $d \in [k, \lfloor n / 2 \rfloor]$, and every explicit route (simplicity, valid edges, terminal membership, and pairwise disjoint interiors outside both terminal blocks). At the top level it independently enumerates every anchored all-hit marking with index $0$ marked, confirms exact set equality with the certificate's `HITS` section, verifies connectivity of the unmarked core after discarding both layers at every mark, and checks that every block with at most one mark meets the unmarked core. The literal bitmask audits ([verifier/audit.py](../verifier/audit.py) and [verifier/check_p9_p10.py](../verifier/check_p9_p10.py)) also evaluate monotone havens directly over all vertex subsets with zero symmetry reductions. The general theorem rests on the analytical proof above, independent of the number of finite instances checked.

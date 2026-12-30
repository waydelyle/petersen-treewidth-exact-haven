"""Standalone exact verification of tw(P(9, 2)) = 5 and tw(P(10, 2)) = 6.

Demonstrates directly that the general sufficient bound n >= 2k^2 + k + 1
(which gives n >= 11 at k = 2) is not optimal at k = 2: the exact stabilization
threshold for k = 2 is n = 10, since tw(P(9, 2)) = 5 and tw(P(10, 2)) = 6.

Standard library only. All checks survive python -O.
"""
from itertools import combinations
import sys


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def build_petersen(n, k):
    check(0 < 2 * k < n, 'invalid parameters')
    N = 2 * n
    adj = [set() for _ in range(N)]
    for i in range(n):
        for u, v in [(i, n + i), (i, (i + 1) % n), (n + i, n + (i + k) % n)]:
            adj[u].add(v)
            adj[v].add(u)
    check(
        all(len(a) == 3 and v not in a and all(v in adj[u] for u in a) for v, a in enumerate(adj)),
        'graph is not simple 3-regular',
    )
    return adj


def verify_upper_bound(adj, order, target_width):
    N = len(adj)
    check(sorted(order) == list(range(N)), 'order is not a permutation')
    rank = {v: i for i, v in enumerate(order)}
    messages = [{v} | {u for u in adj[v] if rank[u] > rank[v]} for v in order]
    bags = []
    parent = []
    occur = [set() for _ in range(N)]
    for i, v in enumerate(order):
        bag = set(messages[i])
        rest = bag - {v}
        if rest:
            p = min(rank[u] for u in rest)
            messages[p].update(rest)
        else:
            p = -1
        check((i < p < N) if i < N - 1 else (p == -1), 'invalid tree parent pointer')
        bags.append(bag)
        parent.append(p)
        for u in bag:
            occur[u].add(i)

    actual_width = max(len(b) for b in bags) - 1
    check(actual_width == target_width, f'expected width {target_width}, got {actual_width}')

    for v, nbrs in enumerate(adj):
        check(occur[v], f'vertex {v} uncovered')
        for u in nbrs:
            check(occur[v] & occur[u], f'edge ({v}, {u}) uncovered')
        edges_in_subtree = sum(1 for j in occur[v] if parent[j] in occur[v])
        check(edges_in_subtree == len(occur[v]) - 1, f'running intersection fails for {v}')

    return len(bags), actual_width


def verify_literal_haven(adj, target_width):
    """Exhaustively verify a monotone haven of order target_width + 1.

    For every deletion set S with 0 <= |S| <= target_width, H(S) selects the
    largest connected component of G - S (breaking ties by smallest vertex ID).
    Monotonicity H(S) subseteq H(S \\ {x}) is checked for every x in S without
    symmetry reduction.
    """
    N = len(adj)
    full = (1 << N) - 1
    edge_masks = [0] * N
    for u, nbrs in enumerate(adj):
        m = 0
        for v in nbrs:
            m |= 1 << v
        edge_masks[u] = m

    previous = {}
    total_sets = 0
    total_inclusions = 0
    for size in range(target_width + 1):
        current = {}
        for subset in combinations(range(N), size):
            mask = 0
            for x in subset:
                mask |= 1 << x
            rem = full ^ mask
            comps = []
            while rem:
                seed = rem & -rem
                comp = seed
                active = seed
                while active:
                    bit = active & -active
                    active ^= bit
                    nb = edge_masks[bit.bit_length() - 1] & rem & ~comp
                    comp |= nb
                    active |= nb
                comps.append(comp)
                rem ^= comp
            check(bool(comps), 'empty remainder graph')
            comps.sort(key=lambda c: (-bin(c).count('1'), c & -c))
            chosen = comps[0]
            for x in subset:
                pred = previous[mask ^ (1 << x)]
                check((chosen & ~pred) == 0, f'haven monotonicity fails at {subset}')
                total_inclusions += 1
            current[mask] = chosen
            total_sets += 1
        previous = current

    return total_sets, total_inclusions


def main():
    cases = [
        (
            9,
            2,
            5,
            [0, 1, 2, 4, 9, 11, 12, 14, 3, 5, 7, 6, 8, 10, 13, 15, 16, 17],
        ),
        (
            10,
            2,
            6,
            [v for i in range(9, -1, -1) for v in (10 + i, i)],
        ),
    ]
    for n, k, tw, order in cases:
        adj = build_petersen(n, k)
        bags, width = verify_upper_bound(adj, order, tw)
        deletions, inclusions = verify_literal_haven(adj, tw)
        print(
            f'PASS exact P({n},{k}) tw={width} bags={bags} '
            f'haven={tw + 1} deletions={deletions} inclusions={inclusions}'
        )


if __name__ == '__main__':
    try:
        main()
    except ValueError as err:
        sys.exit('REJECT ' + str(err))

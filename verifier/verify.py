"""Generalized Petersen treewidth certificate validator. Standard library only. All checks survive python -O."""
import gzip
import itertools
import sys
from pathlib import Path

def check(ok, reason):
    if not ok:
        raise ValueError(reason)

def component(adj, allowed, x):
    seen = {x}
    queue = [x]
    for y in queue:
        for z in adj[y]:
            if z in allowed and z not in seen:
                seen.add(z)
                queue.append(z)
    return seen

def validate(n, k, width, stream):
    def read():
        s = stream.readline()
        check(s, 'unexpected EOF')
        return s.strip()
    def numbers():
        return list(map(int, read().split()))
    check(read().split() == ['GPTW',str(n),str(k),str(width)], 'wrong claim')
    check(0 < 2*k < n and 0 < width < 2*n, 'invalid parameters')
    N = 2*n
    V = set(range(N))
    adj = []
    for v in range(N):
        layer, i = divmod(v,n)
        step = (1,k)[layer]
        adj.append({(v+n)%N, layer*n+(i-step)%n, layer*n+(i+step)%n})
    check(all(len(a)==3 and v not in a and all(v in adj[u] for u in a)
              for v,a in enumerate(adj)), 'bad graph')
    order = numbers()
    check(sorted(order) == list(range(N)), 'invalid permutation')
    bags, parent = [], []
    occur = [set() for v in range(N)]
    for i in range(N):
        p,*b = numbers()
        check((i<p<N if i<N-1 else p==-1), 'not a rooted tree')
        check(len(b)==len(set(b)) and set(b)<=V and order[i] in b, 'invalid bag')
        bags.append(set(b))
        parent.append(p)
        for v in b:
            occur[v].add(i)
    check(max(map(len,bags))==width+1, 'wrong bag width')
    for v,a in enumerate(adj):
        check(occur[v] and all(occur[v]&occur[w] for w in a), 'uncovered vertex or edge')
        # An induced forest is connected iff edges = vertices minus one.
        check(sum(parent[j] in occur[v] for j in occur[v])==len(occur[v])-1,
              'running intersection fails for '+str(v))
    # Replay elimination independently by sending each residual clique
    # to its earliest vertex. No fill graph or generator data structures.
    rank = {v:i for i,v in enumerate(order)}
    messages = [{v}|{u for u in adj[v] if rank[u]>rank[v]} for v in order]
    for i,v in enumerate(order):
        check(messages[i]==bags[i], 'elimination bag mismatch')
        rest = messages[i]-{v}
        if rest:
            j = min(map(rank.get,rest))
            check(j==parent[i], 'wrong parent')
            messages[j].update(rest)
    kind = read().split()
    if kind[0]=='BRAMBLE':
        check(len(kind)==2, 'bad bramble header')
        family = []
        for _ in range(int(kind[1])):
            row = numbers()
            s = set(row)
            check(s and len(s)==len(row) and s<=V and component(adj,s,min(s))==s, 'bad member')
            halo = s.union(*(adj[x] for x in s))
            check(all(halo & f for f in family), 'non-touching bramble')
            family.append(s)
        tests=0
        for h in itertools.combinations(range(N),width):
            check(any(s.isdisjoint(h) for s in family), 'bramble hit by '+str(h))
            tests+=1
        check(not stream.read().strip(),'trailing data')
        return f'bramble={len(family)} hit_tests={tests}'
    check(kind==['HAVEN'], 'unknown proof type')
    # Translation by one is an automorphism, so only one pair per
    # undirected cyclic distance is needed. Intersecting blocks touch.
    rot = lambda x: (x//n)*n+(x+1)%n
    check({rot(x) for x in V}==V and all({rot(u) for u in adj[x]}==adj[rot(x)] for x in V),
          'bad symmetry')
    block = {v for v in V if v%n<k}
    check(component(adj,block,0)==block, 'disconnected block')
    count = 0
    for d in range(1,n//2+1):
        other = {i+d for i in block}
        if block & other:
            continue
        check(read().split()==['D',str(d)],'distance omitted')
        used = set()
        for _ in range(width):
            path = numbers()
            check(len(path)>=2 and len(path)==len(set(path)) and set(path)<=V, 'not a simple path')
            if path[0] in other:
                path.reverse()
            check(path[0] in block and path[-1] in other, 'wrong terminals')
            check(all(y in adj[x] for x,y in zip(path,path[1:])), 'nonedge in route')
            inside = set(path[1:-1])
            check(not (inside & (block | other | used)), 'route interiors overlap or enter terminal')
            used.update(inside)
            count+=1
    check(read()=='HITS', 'missing exceptions section')
    # Each deletion meets k translates. Fewer than width deletions
    # always miss a block. At equality every all-hit case has distinct
    # deleted indices, and may be rotated until it contains index 0.
    check((width-1)*k<n, 'coverage may fail below top level')
    provided=set()
    for s in stream:
        row=tuple(map(int,s.split()))
        check(row not in provided and len(row)==width, 'duplicate or malformed exception')
        provided.add(row)
    # Generate all choices of successive marked sites whose uncovered
    # intervals have length < k, pruning by remaining reach to n.
    def visit(marked):
        a = marked[-1]
        if len(marked)==width:
            if n-a<=k:
                yield marked
            return
        steps_left=width-len(marked)
        for x in range(max(a+1,n-steps_left*k),min(n,a+k+1)):
            yield from visit(marked+(x,))
    cases=len(provided)
    for marks in visit((0,)):
        check(marks in provided, 'missing all-hit pattern')
        provided.remove(marks)
        # Discard BOTH layers at every hit. This single check handles
        # all layer assignments. At each immediate predecessor,
        # a surviving block contains at least k-1 untouched positions.
        # Check that fact explicitly for blocks with at most one hit.
        clean=V-set(marks)-{x+n for x in marks}
        check(clean and component(adj,clean,min(clean))==clean,'disconnected clean core')
        for i in range(n):
            window = {(i+j)%n for j in range(k)}
            if len(window.intersection(marks))<=1:
                check(window & clean, 'predecessor block misses core')
    check(not provided, 'spurious all-hit pattern')
    return f'haven={width+1} distances={n//2-k+1} routes={count} all_hit={cases}'

if __name__=='__main__':
    try:
        _,path,a,b,w=sys.argv
        with (gzip.open if path.endswith('.gz') else open)(Path(path),'rt',encoding='ascii') as f:
            result=validate(int(a),int(b),int(w),f)
        print(f'PASS P({a},{b}) tw={w} bags={2*int(a)} {result}')
    except (ValueError,IndexError,OSError,EOFError) as err:
        sys.exit('REJECT '+str(err))

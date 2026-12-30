"""Literal haven test using bit masks, without any symmetry or clean-core shortcut."""
from itertools import combinations
from pathlib import Path
import gzip
import io
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import verify

def exhaustive(n,k,t):
    N=2*n
    full=(1<<N)-1
    edges=[0]*N
    for i in range(n):
        for x,y in [(i,n+i),(i,(i+1)%n),(n+i,n+(i+k)%n)]:
            edges[x]|=1<<y
            edges[y]|=1<<x
    windows=[sum((1+(1<<n))<<((i+j)%n) for j in range(k)) for i in range(n)]
    previous={}
    total=checks=exceptional=0
    for size in range(t+1):
        current={}
        for subset in combinations(range(N),size):
            mask=sum(1<<x for x in subset)
            intact=[b for b in windows if not mask&b]
            if intact:
                first=intact[0]
            else:
                exceptional+=1
                first=next(1<<x for x in range(n) if not mask&((1<<x)|(1<<(n+x))))
            active=first&-first
            found=active
            while active:
                bit=active&-active
                active^=bit
                new=edges[bit.bit_length()-1]&~found&(full^mask)
                active|=new
                found|=new
            if size<t and (not intact or any(b&~found for b in intact)):
                raise ValueError('bad smaller component')
            for x in subset:
                if found&~previous[mask^(1<<x)]:
                    raise ValueError('nonmonotone')
                checks+=1
            current[mask]=found
            total+=1
        previous=current
    print(f'PASS literal P({n},{k}) deletions={total} inclusions={checks} all_hit={exceptional}')

def reject(n,k,t,rows,why):
    try:
        verify.validate(n,k,t,io.StringIO(''.join(rows)))
    except ValueError as e:
        if str(e)!=why:
            raise
        print('EXPECTED REJECT',why)
    else:
        raise ValueError('accepted corruption')

exhaustive(5,1,4)
exhaustive(11,2,6)
with gzip.open(ROOT/'certificates'/'proofs'/'P11_2.cert.gz','rt',encoding='ascii') as f:
    lines=f.readlines()
reject(11,2,6,lines[:-1],'missing all-hit pattern')
bad=lines.copy()
i=bad.index('D 5\n')
bad[i+1]=bad[i+2]
reject(11,2,6,bad,'route interiors overlap or enter terminal')
bad=lines.copy()
bad[i+1]='1 3 4 5\n'
reject(11,2,6,bad,'nonedge in route')
bad=(ROOT/'certificates'/'control.cert').read_text(encoding='ascii').splitlines(True)
bad[-1]='0 2\n'
reject(5,2,4,bad,'bad member')

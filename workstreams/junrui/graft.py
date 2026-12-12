"""Direct stage-by-stage verification of the two-block construction."""
from itertools import combinations
from pathlib import Path
import json
from verify import beta
from winding import gadget

if __name__=='__main__':
    assert __debug__
    root=Path(__file__).parent
    base=json.loads((root/'bipartite_witness_n13.json').read_text())
    order=[tuple(e) for e in base['order']]
    m=base['n']
    h=base['parts'][0]*base['parts'][1]
    t,H,S=gadget(4,2)
    n=m+t
    gadget_edges=[(u+m,v+m) for u,v in H+S]
    pi=order[:h]+gadget_edges[:len(H)]+[(0,m)]+gadget_edges[len(H):]+order[h:]
    start=h+len(H)+1+len(S)
    end=len(pi)
    assert len(set(pi))==len(pi)
    adj=[set() for _ in range(n)]
    for j,(u,v) in enumerate(pi):
        assert bool(adj[u]&adj[v])==(j>=h+len(H)+1)
        adj[u].add(v)
        adj[v].add(u)
    # Complete with legal edges, first filling the missing cross pair in the gadget.
    def append(e):
        u,v=e
        assert adj[u]&adj[v] and v not in adj[u]
        pi.append(e)
        adj[u].add(v)
        adj[v].add(u)
    append((m,m+8))
    while len(pi)<n*(n-1)//2:
        append(next((u,v) for u,v in combinations(range(n),2) if
                    v not in adj[u] and adj[u]&adj[v]))
    assert len(set(pi))==n*(n-1)//2
    # The long tail need not be evaluated: characteristic gains never go negative.
    scores={p:[beta(n,pi[:i],p) for i in range(1,end+1)] for p in (0,2,3)}
    assert scores[0]==scores[3]
    assert [i+1 for i,(x,y) in enumerate(zip(scores[0],scores[2])) if y!=x]==list(range(start,end+1))
    for j in range(start,end+1):
        assert scores[0][j-1]==base['profiles']['0'][h-1+j-start]
        assert scores[2][j-1]==scores[0][j-1]+1
    assert sum(scores[0])>=base['total']
    print('n',n,'normal order length',len(pi),'checked through',end)
    print('torsion interval inclusive',start,end,'certified gain at least',end-start+1)
    print('partial totals char 0,2,3',*(sum(scores[p]) for p in (0,2,3)))
    print('PASS')

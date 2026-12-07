from verify_quotient import *
import random

def run():
    rng=random.Random(20261206)
    for n,num,minh in [(7,24,8),(8,12,12)]:
        seen=set();raw=compressed=0;best=None
        while len(seen)<num:
            order=list(range(len(pairs(n))));rng.shuffle(order);H=0
            for i in order:
                J=H|(1<<i)
                if all(J&t!=t for t in tris(n)): H=J
            if H in seen or H.bit_count()<minh:continue
            seen.add(H);target,states=brute(n,H);value.cache_clear();got=quotient(n,H);qstates=value.cache_info().currsize
            assert got==target,(n,H,got,target)
            raw+=states;compressed+=qstates
            if best is None or states/qstates>best[0]:best=(states/qstates,H,states,qstates,target)
        print(n,len(seen),raw,compressed,best,flush=True)
if __name__=='__main__':run()

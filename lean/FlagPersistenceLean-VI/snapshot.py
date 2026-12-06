from temporal_pairs import solve
from itertools import combinations
from ast import literal_eval
import csv

def snapshots(live,m,M,r,right=False):
    r=min(r,m); N=1<<M; widths=[]
    for j in range(r):
        a=j*m//r+1;b=(j+1)*m//r
        widths.append((b if right else a,b-a+1))
    # highest required live count first, then monotonically increasing suffix masks
    dp=[0]*N
    for k,w in reversed(widths):
        best=dp[:]
        for i in range(M):
            t=1<<i
            for s in range(N):
                if s&t:best[s]=max(best[s],best[s^t])
        dp=[best[s]+w*s.bit_count() if live[s].bit_count()>=k and best[s]>=0 else -10**9 for s in range(N)]
    return max(dp)

def main():
    rows=[]; checks=0
    # All nonisomorphic connected through n=5 plus 5 named examples from previous corpus with <= 12 suffix edges.
    import networkx as nx
    cases=[]
    for row in csv.DictReader(open('prior_connected.csv')):
        if int(row['n'])<=5:
            G=nx.from_graph6_bytes(row['graph6'].encode());cases.append((row['graph6'],len(G),list(G.edges)))
    for row in list(csv.DictReader(open('prior_temporal_results.csv')))[-5:]:
        if int(row['n'])*(int(row['n'])-1)//2-int(row['h'])<=12:cases.append((row['name'],int(row['n']),literal_eval(row['edges'])))
    # add first six-vertex counterexamples with 10 or fewer suffix edges
    for row in csv.DictReader(open('extended_temporal.csv')):
        if int(row['n'])==6 and int(row['best_pair'])>int(row['exact']):
            G=nx.from_graph6_bytes(row['graph6'].encode());cases.append((row['graph6'],len(G),list(G.edges)))
    for name,n,H in cases:
        out,(W,live,C,J)=solve(n,H); m=len(H);M=(len(live)).bit_length()-1;p=m*(m+1)//2;exact=out[0]-p
        for r in sorted({1,min(2,m),min(4,m),m}):
            lo=snapshots(live,m,M,r,True);hi=snapshots(live,m,M,r,False);err=((m+r-1)//r-1)*M
            assert lo<=exact<=hi and hi-exact<=err and exact-lo<=err
            assert hi-lo<=((m+r-1)//r)*M
            assert hi-lo<=err  # additional empirical observation, not a general theorem
            if r==m:assert lo==exact==hi
            rows.append([name,n,m,M,r,p+lo,p+exact,p+hi,err]);checks+=1
    with open('snapshots.csv','w') as f:
        w=csv.writer(f);w.writerow(['name','n','h','suffix_edges','stages','lower','exact','upper','error_bound']);w.writerows(rows)
    print('snapshot cases',len(cases),'bracket checks',checks,'full stage exact',sum(a[4]==a[2] and a[5]==a[6]==a[7] for a in rows),'all assertions passed')
if __name__=='__main__':main()

"""Exact parameters (x,y,h,sigma,D,P,kappa) of a blow-up of a triangle-free template F
with class weights w and a partition of every class into X/Y/E fractions.
Works with Fractions (exact) or floats (search)."""
def params(adj, w, part):
    t = len(w)
    m = [[w[i]*part[i][s] for s in range(3)] for i in range(t)]  # s=0 X, 1 Y, 2 E
    x = sum(m[i][0] for i in range(t)); y = sum(m[i][1] for i in range(t)); e = sum(m[i][2] for i in range(t))
    f = [sum(w[j] for j in range(t) if adj[i][j]) for i in range(t)]
    h = sum(w[i]*f[i] for i in range(t))/2
    Q = sum(w[i]*f[i]*f[i] for i in range(t))
    sigma = h - Q
    c = sum(m[i][0]*m[j][1] for i in range(t) for j in range(t) if adj[i][j])
    k = (sum(m[i][0]*m[j][0] for i in range(t) for j in range(t) if adj[i][j]) +
         sum(m[i][1]*m[j][1] for i in range(t) for j in range(t) if adj[i][j]))/2
    D = x*y - c
    P = h - c - k
    if e and D:
        s2 = 0
        for i in range(t):
            for j in range(t):
                if m[i][0] and m[j][1]:
                    mult = sum(m[l][2] for l in range(t) if adj[i][l] and adj[j][l])
                    s2 += m[i][0]*m[j][1]*mult*mult
        kappa = s2/(e*e*D)
    else:
        kappa = 0*h
    if x > y:  # PR #9 grid assumes x <= y; swapping X and Y keeps D,P,kappa
        x, y = y, x
    return dict(x=x, y=y, h=h, sigma=sigma, D=D, P=P, kappa=kappa)

def triangle_free(adj):
    t = len(adj)
    return not any(adj[i][j] and adj[j][k] and adj[i][k] for i in range(t) for j in range(t) for k in range(t))

"""Exact density-boundary and dual-budget audit; NOT the production integral."""
from fractions import Fraction as F
import json

S = 10**9
sig = 40899000
step = 2000
params = [(w, c*10**6) for w in (180,270,400,550,750,1000)
          for c in (350,365,375)]
params += [(w, 360*10**6) for w in (350,550,800,1100) for _ in range(3)]
lo = 194500000
count = budgets = 0
minimum_slack = F(1)
while True:
    exact_v = F(lo,S)-4*F(lo,S)**2-F(sig,S)
    V = lo-4*lo*lo//S-sig
    assert F(V-1,S) < exact_v <= F(V,S)
    if V < 0:
        assert exact_v < 0
        break
    hi = lo+step
    assert F(1,8) < F(lo,S) < F(hi,S) < F(1,4)
    for w,c in params:
        d = max(abs(2*lo-c),abs(2*hi-c))
        numerator = w*(V*S+d*d)
        fee = (numerator+100*S-1)//(100*S)
        exact_fee = F(w,100)*(F(V,S)+F(d,S)**2)
        assert F(fee-1,S) < exact_fee <= F(fee,S)
        # Convexity in h and decreasing variance give full-cell coverage.
        for h in (F(lo,S),F(hi,S)):
            true_budget = F(w,100)*(h-4*h*h-F(sig,S)+(2*h-F(c,S))**2)
            assert true_budget <= F(fee,S)
            minimum_slack = min(minimum_slack,F(fee,S)-true_budget)
        budgets += 1
    last_lo = lo
    lo = hi
    count += 1
assert F(last_lo,S)-4*F(last_lo,S)**2-F(sig,S) >= 0
assert F(lo,S)-4*F(lo,S)**2-F(sig,S) < 0
# The admissible upper density root is strictly inside the last closed cell.
required = F(1,48)+F(355,113*128)-F('0.0437272942214410')
reported_loss = F(1649793714680991,10**18)
margin = reported_loss-required
assert margin > F(59,10**9)
# Explicit boundaries of the old/new conditional high-tail hypotheses.
assert F(sig,S) == F(40899,10**6)
assert F('0.040900')-F(sig,S) == F(1,10**6)
print(json.dumps({
    'density_cells':count, 'dual_budget_cells':budgets,
    'last_density_cell':[str(F(last_lo,S)),str(F(lo,S))],
    'terminal_variance':str(F(lo,S)-4*F(lo,S)**2-F(sig,S)),
    'minimum_budget_slack':str(minimum_slack),
    'required_loss_for_benchmark':str(required),
    'conditional_margin_from_reported_loss':str(margin),
    'closed_sigma_threshold':str(F(sig,S)),
    'production_integral_replayed':False},sort_keys=True))
print('PASS: exact closed density coverage and all production dual-budget cells')

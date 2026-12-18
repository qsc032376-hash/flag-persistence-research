"""Tamper with in-memory copies only. Reuse the public no-search verifier."""
import csv
from contextlib import redirect_stdout
from io import StringIO
from verify import HERE, Q, M4, core

if not __debug__:
    raise RuntimeError("enable assertions")

with (HERE/"leaves.csv").open() as fp:
    rows=[tuple(Q(r[x]) for x in ("r_min","r_max","d_min","d_max"))+(r["upper"],)
          for r in csv.DictReader(fp) if Q(r["m"])==M4]


def run(sample):
    with redirect_stdout(StringIO()):
        core(M4,sample,Q(".043723"),(30,710))


def reject(label,sample):
    try:
        run(sample)
    except AssertionError:
        print("REJECT",label)
        return
    raise AssertionError(label)


run(rows)
i=next(j for j,r in enumerate(rows) if r[-1]!="density")
a,b,l,u,val=rows[i]


def change(row):
    return rows[:i]+[row]+rows[i+1:]


reject("missing leaf",rows[:i]+rows[i+1:])
reject("interior gap, same count",change((a,(a+b)/2,l,u,val)))
reject("overlap, same count",change(rows[(i+1)%len(rows)]))
reject("unsupported score reduction",change((a,b,l,u,str(Q(val)-Q(1,10**30)))))
reject("false density exclusion",change((a,b,l,u,"density")))

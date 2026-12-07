"""Verified strengthening by integrating the upper caps within their time bins."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import tempfile

from audit_global import AREA, HERE, early, envelope, floor, make_query, repair, run_queries, time


def main():
    data = {}
    for record in json.loads((HERE/'audit_global_bins.json').read_text()):
        d = F(record['deficit'])
        if d in (F('.0053'), F('.0056')):
            data[d] = {u: envelope(F(u+20,1000))-F(gap)
                       for u,gap,_ in record['bins']}
    for deficit, bins in json.loads((HERE/'audit_global_caps.json').read_text()).items():
        data[F(deficit)] = {u: envelope(F(u,1000))-F(gap) for u,gap in bins}
        assert len(data[F(deficit)]) == len(bins)
    prev = F(0)
    queries, losses = [], []
    for d in sorted(data):
        I = repair(d)
        late = F(0)
        last = 1030
        for left, cap in sorted(data[d].items()):
            assert last <= left and left+20 <= 3300
            last = left+20
            queries.append(make_query(d,I,F(left,1000),cap))
            for k in range(left,last):
                a,b = F(k,1000),F(k+1,1000)
                late += (time(b)-time(a))*max(0,envelope(b)-cap)
        late_num = floor(AREA*late)
        loss = F(late_num,AREA) + prev**2/2 + early(prev)
        print(f'd <= {d}: I <= {I}, {len(data[d])} caps, late >= {late_num}/{AREA}, '
              f'total loss >= {loss}')
        losses.append(loss)
        prev = d
    losses.append(prev**2/2+early(prev))
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'boxes'
        subprocess.run(['g++','-std=c++17','-O3','-fsanitize=undefined',
                        '-fno-sanitize-recover=undefined',HERE/'audit_global_boxes.cpp',
                        '-o',exe],check=True)
        boxes = run_queries(exe,queries)
    assert min(losses) == F(4919043,250000000000)
    print(f'{len(queries)} independent cap queries, {boxes} support boxes')
    print(f'tail loss >= {losses[-1]}, certified minimum {min(losses)}')


if __name__ == '__main__':
    main()

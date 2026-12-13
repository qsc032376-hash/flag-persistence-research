"""Read-only certificate replay. Run with Python 3.10+, no site packages."""
from fractions import Fraction as Q
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv
import json
import subprocess
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(12000)

from benchmark import bracket
from envelope.verify import density, A
from regular.verify import verify as regular

ROOT = Path(__file__).resolve().parent
BASE = Q('.04372729422144104836')
GATE = Q(1, 10**3704)
LOW = Q('.043727294221440456')
BAND = Q('.19459467983998')
UP = Q(45349832739459363, A)
PATH = Q(49568181467332915792875367811, 1143828125000000000000000000000)
HIGH = Q(69954797658688025334267, 1600000000000000000000000)
FIELDS = ('chart id indices x y h sigma D P kappa density_cap anchor rule '
          'base_upper window_extra rounding_extra total_upper signed_margin status').split()
TESTS = ['labelled', 'domain', 'structural', 'asymmetric', 'checkpoint', 'checkpoint/states',
         'regular', 'path', 'high', 'envelope', 'strip']


def run_fixed(name):
    module, _, target = name.partition('/')
    cwd = ROOT/module
    result = subprocess.run([sys.executable, '-BS', (target or 'verify')+'.py'],
                            cwd=cwd, stdout=-1, check=True)
    assert result.stdout == (cwd/((target or 'replay')+'.log')).read_bytes(), name
    output = result.stdout.decode()
    if name == 'path':
        assert 'all orders upper '+str(PATH)+'\n' in output
    if name == 'envelope':
        assert output.endswith(f'Uniform upper {UP*A} / {A}\n')
        assert output.startswith((ROOT/'repair'/'replay.log').read_text())
    if name == 'high':
        assert 'Maximum upper '+str(HIGH)+' < .043722' in output
    if name == 'domain':
        assert 'score <= .043727294221440456' in output and LOW < BASE
    return name


def interval(lo, hi):
    assert lo <= hi
    return f'[{"1e-3704" if lo == GATE else lo},{hi}]'


def entry(name, j, proof, anchor):
    x, y, k, s, d, p, r = key = proof['row']
    assert p == r == 0
    focus = name == 'focused'
    n = 32 if focus else 16
    h = (Q('.24007'), Q('.24013')) if focus else (Q(k, 32), Q(k+1, 32))
    sigma = ((Q('.007576368'), Q('.007636368')) if focus
             else (max(GATE, Q(s, 128)), Q(s+1, 128)))
    if not focus and not s:
        assert sigma[0]*10**3704 == 1
    values = [name, str(j), ' '.join(map(str, key)), interval(Q(x,n), Q(x+1,n)),
              interval(Q(y,n), Q(y+1,n)), interval(*h), interval(*sigma),
              interval(Q(d,2*n), Q(d+1,2*n)), '[0,0]', '[0,0]']
    cap = Q(proof['h_upper'])
    window = rounding = Q(0)
    if proof['status'] == 'IMPOSSIBLE':
        assert not focus and not cap and anchor == '-'
        status = 'STRUCTURAL'
        # Below BAND the low-density integral applies, even if an empty
        # residual cell is read as including the whole original h bin.
        if h[0] <= BAND:
            rule, nominal = 'low-or-empty', LOW
        else:
            rule, nominal = 'empty', Q(0)
        cap = '-'
    else:
        assert proof['status'] == 'OPEN' and cap >= max(h[0], BAND)
        static = Q(density(cap, Q(anchor)), A)
        nominal = min(static, UP)
        rule = 'static' if nominal == static else 'envelope'
        if not focus and j == 44:
            assert key == [6,9,7,3,1,0,0] and cap == Q(7,32)
            nominal, window, rounding, total, _ = regular()
            assert total < static and total < UP
            rule = 'regular'
        if not focus and j in (71,74):
            assert key == [7,8,7,1 if j==71 else 2,2,0,0] and cap == Q(7,32)
            nominal, rule = PATH, 'path'
        status = 'STRICT' if nominal+window+rounding < BASE else 'OPEN'
    total = nominal+window+rounding
    assert status == 'OPEN' or total < BASE
    return values + list(map(str, [cap, anchor, rule, nominal, window, rounding,
                                  total, BASE-total, status]))


def review_ledger():
    raw = json.loads((ROOT/'structural'/'bounds.json').read_text())
    with (ROOT/'ledger.csv').open(newline='') as f:
        reader = csv.reader(f)
        assert next(reader) == FIELDS
        ledger = list(reader)
    assert len(ledger) == 79
    i = 0
    for name, size in [('focused',3), ('global',76)]:
        assert len(raw[name]) == size
        by_status = {s: [] for s in ['STRICT','STRUCTURAL','OPEN']}
        upper, positive = [], []
        for j, proof in enumerate(raw[name], 1):
            line = ledger[i]
            assert line == entry(name, j, proof, line[FIELDS.index('anchor')]), (name,j)
            assert line[2] == (ROOT/(name+'.chart.txt')).read_text().splitlines()[j]
            by_status[line[-1]].append(j)
            upper.append(Q(line[-3]))
            if line[-1] == 'STRICT':
                positive.append(Q(line[-2]))
            i += 1
        assert by_status['OPEN']
        print(name, 'upper', max(upper), 'strict score', by_status['STRICT'],
              'structural', by_status['STRUCTURAL'])
        print(name, 'OPEN', len(by_status['OPEN']), by_status['OPEN'])
        if positive:
            print('Minimum certified lower margin on score-excluded rows', min(positive))


def main():
    assert len(sys.argv) == 1
    # Every subprocess reads only fixed data. The slow directed sweeps may overlap.
    with ThreadPoolExecutor(max_workers=2) as workers:
        for module in workers.map(run_fixed, TESTS):
            print('REPLAY', module, flush=True)
    lo, hi = bracket()
    assert BASE < lo < hi and hi-lo == Q(1,10**7460)
    assert (ROOT/'lower.txt').read_text() == '0.'+str(int(lo*10**7460)).zfill(7460)+'\n'
    gap = Q(49999999999959, 10**7422)
    assert Q('0.49999999999959')*GATE**2 == gap
    assert Q('.0039')*(20*GATE)**2 > gap
    assert lo-(hi-gap) == Q(49999999999959*10**38-1,10**7460) > 0
    assert max(LOW, HIGH, Q('.04372'), hi-Q('.000003')) < lo
    assert Q(1, 10**3412) > 20*GATE
    print('Strip lower margin (49999999999959 * 10^38 - 1) / 10^7460')
    review_ledger()
    print('Verified partial certificates. MACRO SEPARATION OPEN. FULL CLOSURE OPEN.')


if __name__ == '__main__':
    main()

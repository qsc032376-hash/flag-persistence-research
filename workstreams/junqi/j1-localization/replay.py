"""Run every J1 replay from its own directory and compare the recorded bytes."""
import argparse
import json
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def execute(file):
    path = HERE / file
    return subprocess.check_output(
        [sys.executable, '-BS', path.name], cwd=path.parent,
    )


def curvature():
    output = execute('../effective-local-radius/verify_curvature.py')
    data = json.loads((HERE.parent / 'effective-local-radius' /
                       'curvature_certificate.json').read_text())
    band = data['split_bands']['whole_smaller_side']
    assert F('.432584') <= F(data['alpha_star'][0])
    assert F(data['alpha_star'][1]) <= F('.432585')
    assert F(data['B_star'][0]) >= F('.04372729')
    assert F(data['K'][0])/2 >= F('.23489')
    assert F(band['left_secant'][0]) >= F('.23367')
    assert F(band['sharp_quadratic_gap'][0]) >= F('.21166')
    print(output.decode().strip())
    print('PASS split inputs used in the annuli')


def main():
    if not __debug__:
        raise SystemExit('run with assertions enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--with-curvature', action='store_true',
                        help='also check the adjacent split certificate')
    args = parser.parse_args()
    if args.with_curvature:
        curvature()
    for file in ['slopes/verify.py', 'envelope/verify.py', 'envelope/dense.py',
                 'low-S/verify.py', 'ranks/verify.py', 'finite.py', 'verify.py']:
        log = Path(file)
        expected = (log.with_name('replay.log') if log.name == 'verify.py'
                    else log.with_suffix('.log'))
        result = execute(file)
        if result != (HERE / expected).read_bytes():
            raise SystemExit(f'{file} output differs from {expected}')
        print(f'PASS {file} matches {expected}')
        if file == 'verify.py':
            print(result.decode().strip())


if __name__ == '__main__':
    main()

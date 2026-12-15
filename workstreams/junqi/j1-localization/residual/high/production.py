"""Reconstruct PR #18's upstream commands from immutable revisions."""
from hashlib import sha256
from pathlib import Path
from subprocess import run, check_output
from tempfile import TemporaryDirectory

S = '994566d1b464eaa609271013f488902e7e8933c7:workstreams/sicheng/lxxvi-j1/'
R = '7127342f9c3b235a076ce00216e5168080e939b3:workstreams/junrui/v2/c65d0014fec2134c8070/'


def checked(tmp, argv):
    print("$", *argv, flush=True)
    completed = run(argv, cwd=tmp)
    print("exit", completed.returncode, flush=True)
    completed.check_returncode()


def main():
    with TemporaryDirectory() as tmp:
        for name in ('high.cpp', 'check_pairs.cpp', 'replay_high.py'):
            source = check_output(['git', 'show', S + name])
            if name.endswith('.cpp') and source != check_output(['git', 'show', R + name]):
                raise SystemExit("source mismatch")
            print(name, sha256(source).hexdigest(), flush=True)
            (Path(tmp)/name).write_bytes(source)
        checked(tmp, ['timeout', '360', 'python3', '-S', 'replay_high.py', '--sanitize'])
        checked(tmp, ['timeout', '60', 'c++', '-O3', '-std=c++17', 'check_pairs.cpp', '-o', 'check_pairs'])
        checked(tmp, ['timeout', '120', './check_pairs'])


if __name__ == '__main__':
    main()

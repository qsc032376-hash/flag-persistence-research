"""Second propagation of H49 and H51. No calls to forward grid generators."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as Q
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")
ROOT = Path(__file__).resolve().parent


def checks(exe):
    for name, prefix, mode, count in [("bilateral10", "grid ", 3, 7),
                                      ("match10", "cell ", 4, 4)]:
        lines = (ROOT/"certificates"/(name+".log")).read_text().splitlines()
        rows = [line.split() for line in lines if line.startswith(prefix)]
        assert len(rows) == count
        for row in rows:
            assert row[9] == "psi"
            yield exe, list(map(int, row[1:9]))+[mode], Q(row[10])


def verify(job):
    exe, args, expected = job
    n, m = args[:2]
    data = " ".join(map(str, args))
    total = int(subprocess.check_output([exe], input=data+"\n", text=True))
    actual = Q(total, 48*n**4*10**19*m**2)
    assert actual == expected, (args, actual, expected)
    return data+" "+str(actual)


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        src = (ROOT.parent/"round-9"/"backward9.cpp").read_text()
        # H51 reserves 5% of the fill debit on BOTH orientations.
        key = "(mode==4 && k*2>=n)"
        assert src.count(key) == 1
        cpp = Path(folder)/"reader.cpp"
        cpp.write_text(src.replace(key, "(mode==4)"))
        exe = cpp.with_suffix("")
        subprocess.run(["g++", "-std=c++17", "-O3", "-fsanitize=signed-integer-overflow",
                        "-fno-sanitize-recover=all", cpp, "-o", exe], check=True)
        with ThreadPoolExecutor(max_workers=3) as pool:
            for line in pool.map(verify, checks(exe)):
                print(line, flush=True)
    print("PASS 7 + 4 exact reverse clock totals")

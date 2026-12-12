"""Replay n=7..13 using the same unrestricted signed search as n=14,15."""
import subprocess
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor

here=Path(__file__).resolve().parent
compiler=sys.argv[1:] or ['c++']
def run(n):
    with TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'solver.exe')
        subprocess.run([*compiler,'-O3','-std=c++17',f'-DSIZE={n}','signed.cpp','-o',exe],
                       check=True,cwd=here)
        build=subprocess.check_output([sys.executable,'-B','build.py',str(n)],cwd=here,text=True)
        replay=subprocess.check_output([sys.executable,'-B','signed.py',exe,'2',str(n)],cwd=here,text=True)
        return f'n={n}\n'+build+replay
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=2) as pool:
        for report in pool.map(run,range(7,14)):
            print(report.rstrip(),flush=True)

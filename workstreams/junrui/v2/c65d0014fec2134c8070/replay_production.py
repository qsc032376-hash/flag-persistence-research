"""Pinned, reviewed C++ sources; builds/caches outside Git. No Git writes."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

SHA = '994566d1b464eaa609271013f488902e7e8933c7'
ZIG = 'C:/Users/18658/Desktop/flag-persistence-research-main/zigdeps/ziglang/zig.exe'
OUT = Path(__file__).resolve().parent

def main():
    records = []
    def record(**kw):
        records.append(kw)
        print(json.dumps(kw), flush=True)
    try:
        with tempfile.TemporaryDirectory(prefix='junrui-j1-production-') as tmp:
            env = dict(os.environ)
            env['ZIG_GLOBAL_CACHE_DIR'] = str(Path(tmp)/'global-cache')
            env['ZIG_LOCAL_CACHE_DIR'] = str(Path(tmp)/'local-cache')
            for name in ('high.cpp','check_pairs.cpp'):
                data = subprocess.check_output(['git','show',f'{SHA}:workstreams/sicheng/lxxvi-j1/{name}'])
                # Preserve the exact source bytes as a reviewable pinned artifact.
                (OUT/name).write_bytes(data)
                record(source=name,commit=SHA,sha256=hashlib.sha256(data).hexdigest())
            for source,args in [('high.cpp',['40899000','2000','7000']),('check_pairs.cpp',[])]:
                exe = str(Path(tmp)/(Path(source).stem+'.exe'))
                cmd = [ZIG,'c++','-std=c++17','-O3','-fsanitize=undefined',
                       '-fno-sanitize-recover=all',str(OUT/source),'-o',exe]
                record(command=cmd)
                try:
                    built = subprocess.run(cmd,env=env,capture_output=True,text=True)
                except OSError as exc:
                    record(stage='compiler_launch',status='BLOCKED',exception=type(exc).__name__,
                           errno=exc.errno,winerror=getattr(exc,'winerror',None),message=str(exc))
                    return 4
                record(stage='compile',exit_code=built.returncode,stdout=built.stdout,stderr=built.stderr)
                if built.returncode:
                    return 2
                run = subprocess.run([exe,*args],env=env,capture_output=True,text=True)
                record(stage='execute',exit_code=run.returncode,stdout=run.stdout,stderr=run.stderr)
                if run.returncode:
                    return 3
                if source == 'high.cpp':
                    assert list(map(int,run.stdout.split())) == [40899000,2000,7000,197022000,1649793714680991,1629282253322874]
                else:
                    assert run.stdout.strip() == '120060000 oriented intervals checked'
            record(status='PASS')
            return 0
    except OSError as exc:
        record(status='BLOCKED',exception=type(exc).__name__,errno=exc.errno,
               winerror=getattr(exc,'winerror',None),message=str(exc))
        return 4
    finally:
        (OUT/'production.log').write_text('\n'.join(json.dumps(r) for r in records)+'\n',encoding='utf-8')

if __name__ == '__main__':
    raise SystemExit(main())

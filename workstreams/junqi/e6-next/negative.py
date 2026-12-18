"""Fail-closed replay controls with disposable input copies."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from shutil import copytree
import sys
import verify as check

if not __debug__:
    raise RuntimeError("enable assertions")


def reject(name, text, fake, file='ledger.csv', code='check_ledger'):
    with TemporaryDirectory() as tmp:
        target = Path(tmp)/'next'
        copytree(check.HERE,target)
        p = target/file
        source = p.read_text()
        assert text in source
        p.write_text(source.replace(text,fake,1))
        fragment = (f'import verify; verify.HERE = verify.Path({str(target)!r}); '
                    f'verify.{code}()')
        result = run([sys.executable,'-BS','-c',fragment],
                     cwd=check.HERE,capture_output=True,text=True)
        assert result.returncode and 'AssertionError' in result.stderr
        print('REJECT',name)


if __name__=='__main__':
    check.run(check.OLD,'negative','negative')
    print((check.OLD/'negative.log').read_text(),end='')
    reject('new ledger zero gate','1e-3704','0')
    reject('focused row promoted',',OPEN\n',',STRICT\n')
    reject('optimistic strict score','10758465237269893/','10758465237269892/')
    reject('variance upper understated','final upper/1e-18 43698621849550941','final upper/1e-18 43698621849550940',
           'variance/replay.log')
    reject('focused witness relabelled','14 17 0 0','15 16 0 0','delayed/replay.log','chronology')

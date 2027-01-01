"""H62-U+ and H62-W. Paired all-order grids. Only mode zero is used."""
from fractions import Fraction as Q
from math import floor
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import passage12 as base

if not __debug__:
    raise RuntimeError("assertions required")


def specialize(s,n,C,Y,rev):
    # Adjust the two column thresholds and fixed array dimensions in
    # the two C++ readers separately. No V masks are used on these inputs.
    assert '[400]' in s and 'n<=512' in s
    s=s.replace('[400]',f'[{n}]').replace('n<=512',f'n=={n}')
    if rev:
        s=base.change(s,'t>=114) next=min(next,9LL)',f't>={C}) next=min(next,{Y}LL)')
        s=base.change(s,'t>=9) next=min(next,114LL)',f't>={Y}) next=min(next,{C}LL)')
    else:
        s=base.change(s,'S*513',f'S*{n+1}')
        s=base.change(s,'114LL:9LL',f'{C}LL:{Y}LL')
        s=base.change(s,'last>=114)h=min(h,9LL)',f'last>={C})h=min(h,{Y}LL)')
        s=base.change(s,'last>=9)h=min(h,114LL)',f'last>={Y})h=min(h,{C}LL)')
    return s


def profile(path,tag,n,caps,rho):
    k,l,s,t,x,y,cut,extra,col,tail=caps
    a,b,d,m=map(Q,(".4996",".5004",".0394",".0415"))
    assert n in (400,640) and n%4==0
    assert 0<s<cut<k<n-s and 0<t<col<l<n//2<k
    assert 0<extra<x and 0<tail<y
    assert x*b < rho*a*n
    I=(b*x/n)**2/4
    H=Q(".24007")-I
    assert 1-Q(".24013")/(a*b)>d and 1-4*H<m
    assert I<Q(".5")-2*H
    pay=floor(415*(1-rho))
    den=48*n**4*10**19*(n//4)**2
    assert 20*den<2**125 and 16*54*5004**2*n*n < 2**63
    fee=I*(Q(".5")-2*H-I/2)
    initial=base.prior.f.profile(4996)-(a*b*d)**2/2+fee
    builds=[]
    for rev,source in enumerate((base.forward_source,base.reverse_source)):
        src=path/f"reader{rev}.cpp"
        src.write_text(specialize(source(),n,col,tail,rev))
        binary=src.with_suffix("")
        subprocess.run(["g++","-O3","-std=c++17","-fsanitize=signed-integer-overflow",
                        "-fno-sanitize-recover=all",str(src),"-o",str(binary)],check=True)
        builds.append(binary)
    for tr in (0,1):
        K,L,S,T,X,Y=(l,k,t,s,y,x) if tr else (k,l,s,t,x,y)
        args=(n,n//4,K,L,4996,5000,394,415,S,T,X,Y,pay,extra,cut,0,0,0)
        given=" ".join(map(str,args))+"\n"
        r=[list(map(int,subprocess.check_output([exe],input=given,text=True).split()))
           for exe in builds]
        assert r[0][1:]==[den] and r[0][:1]==r[1]
        psi=Q(r[0][0],den)
        net=initial+max(a*b*psi,psi/4)
        top=base.prior.f.up(net)
        assert net<=Q(top)<base.prior.f.BLO and Q(top)-net<Q(1,10**15)
        print(tag,tr,*args,"column",col,tail,"psi",psi,"fee",fee,"raw",net,"upper",top,flush=True)


if __name__=="__main__":
    with TemporaryDirectory() as tmp:
        profile(Path(tmp),"U+",400,(320,160,10,7,14,32,196,3,114,9),Q(".036"))
        profile(Path(tmp),"W",640,(500,271,16,11,21,51,308,4,181,13),Q(".033"))
    print("PASS four all-order extension grids with paired readers")

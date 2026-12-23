# Own check for #222: for each claimed record gap, both ends are sums of two squares (explicit a,b found by search)
# and no integer strictly inside is. Test: n is SOS iff every prime p = 3 mod 4 has even exponent; full trial division.
import sys
from math import isqrt
L=isqrt(2*10**12)+2
sv=bytearray([1])*(L+1); sv[0]=sv[1]=0
for i in range(2,isqrt(L)+1):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
P=[i for i in range(2,L+1) if sv[i]]
def fac(n):
    f={}
    for p in P:
        if p*p>n: break
        while n%p==0: n//=p; f[p]=f.get(p,0)+1
    if n>1: f[n]=f.get(n,0)+1
    return f
def sos(n): return all(e%2==0 for p,e in fac(n).items() if p%4==3)
def rep(n):
    for a in range(isqrt(n//2)+1):
        b2=n-a*a; b=isqrt(b2)
        if b*b==b2: return a,b
recs=[(706420676180,706420676296),(942685585700,942685585817),(1147036491089,1147036491208),(1379086399249,1379086399370),(1817480166581,1817480166706)]
for a,b in recs:
    ra,rb=rep(a),rep(b)
    inner=sum(sos(n) for n in range(a+1,b))
    print(a,b,b-a,"ends:",ra,rb,"interior SOS:",inner, flush=True)

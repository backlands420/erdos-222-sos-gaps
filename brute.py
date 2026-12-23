import sys
N=int(sys.argv[1]); s=set()
import math
for a in range(int(math.isqrt(N))+1):
  for b in range(a,int(math.isqrt(N))+1):
    if a*a+b*b<N: s.add(a*a+b*b)
s.discard(0); l=sorted(s); print(l[-1], sum(1 for x in l), max(l[i+1]-l[i] for i in range(len(l)-1)))

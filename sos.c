// Gaps between sums of two squares. n is SOS iff every prime p≡3 mod 4 has even exponent.
// Segmented: for primes p≡3 (mod 4), p<=sqrt(hi), XOR parity at multiples of p^j; then require odd part ≡1 mod 4.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef unsigned long long u64;
static u64 *P3; static int nP3;
int main(int argc,char**argv){
  u64 lo=strtoull(argv[1],0,10), hi=strtoull(argv[2],0,10); // scan [lo,hi)
  u64 chunk=strtoull(argv[3],0,10); int thr=atoi(argv[4]); const char*out=argv[5];
  u64 sq=(u64)sqrtl((long double)hi)+2;
  char*isc=calloc(sq+1,1); P3=malloc(sizeof(u64)*(sq/2+10)); nP3=0;
  for(u64 i=2;i<=sq;i++) if(!isc[i]){ if(i%4==3) P3[nP3++]=i; for(u64 j=i*i;j<=sq;j+=i) isc[j]=1; }
  u64 nch=(hi-lo+chunk-1)/chunk;
  FILE*fo=fopen(out,"w");
  #pragma omp parallel for schedule(dynamic,1) num_threads(thr)
  for(u64 c=0;c<nch;c++){
    u64 a=lo+c*chunk, b=a+chunk; if(b>hi)b=hi;
    const u64 S=1<<20; unsigned char*seg=malloc(S);
    u64 first=0,last=0,cnt=0; u64 maxg=0,maxat=0; char buf[1<<16]; int bl=0;
    for(u64 s=a;s<b;s+=S){
      u64 e=s+S; if(e>b)e=b; u64 len=e-s; memset(seg,0,len);
      for(int i=0;i<nP3;i++){ u64 p=P3[i]; if(p*p>e) break; // p^2>e: p can still divide with exponent 1 -> but then cofactor<p ... handle: need all p<=sqrt(n)
        int j=1; for(u64 q=p; ; j++){ if(j&1){ u64 st=(s+q-1)/q*q; u64 r=(st/q)%p; for(u64 m=st;m<e;m+=q){ if(r) seg[m-s]=1; if(++r==p) r=0; } } if(q> e/p) break; q*=p; }
      }
      // primes p with p<=sqrt(e) handled; for n in segment, primes up to sqrt(n)<=sqrt(e) all included (since p*p>e => p>sqrt(n)).
      for(u64 i=0;i<len;i++){ if(seg[i]) continue; u64 n=s+i; if(n==0) continue;
        u64 m=n>>__builtin_ctzll(n); if((m&3)!=1) continue;
        cnt++; if(first==0) first=n; else { u64 g=n-last; if(g>maxg){maxg=g;maxat=last;} if(g>=100 && bl<60000) bl+=sprintf(buf+bl,"G %llu %llu %llu\n",last,n,g);} last=n; }
    }
    #pragma omp critical
    { fprintf(fo,"C %llu %llu %llu %llu %llu %llu %llu\n",a,b,first,last,maxg,maxat,cnt); fwrite(buf,1,bl,fo); fflush(fo);} 
    free(seg);
  }
  fclose(fo); return 0;
}

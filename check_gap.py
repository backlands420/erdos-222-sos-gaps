# Independent check of a gap between consecutive sums of two squares, via full factorisation (sympy).
import sys
from sympy import factorint
from math import isqrt
def is_sos(n):
  return all(e%2==0 for p,e in factorint(n).items() if p%4==3)
def rep(n):
  # brute force a^2+b^2=n (a up to sqrt(n/2)) only for endpoints; use sympy's sum of squares
  from sympy.solvers.diophantine.diophantine import sum_of_squares
  for t in sum_of_squares(n,2,zeros=True): return t
gaps=[(706420676180,706420676296),(942685585700,942685585817),(1147036491089,1147036491208),(1379086399249,1379086399370),(1817480166581,1817480166706)]
for a,b in gaps:
  ra,rb=rep(a),rep(b)
  assert ra[0]**2+ra[1]**2==a and rb[0]**2+rb[1]**2==b
  inner=[n for n in range(a+1,b) if is_sos(n)]
  print(a,b,b-a,'a=%d^2+%d^2'%ra,'b=%d^2+%d^2'%rb,'interior SOS:',len(inner))

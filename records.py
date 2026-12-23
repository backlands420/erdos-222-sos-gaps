#!/usr/bin/env python3
"""Merge sos.c chunk output: check the chunks tile [0, X) contiguously, rebuild boundary gaps,
and print the record gaps (all gaps >= 100 are logged inside chunks)."""
import sys
C, G = [], []
for fn in sys.argv[1:]:
    for l in open(fn):
        p = l.split()
        if p[0] == "C": C.append(tuple(map(int, p[1:])))
        elif p[0] == "G": G.append(tuple(map(int, p[1:])))
C.sort()
pre, x = [], 0
for c in C:
    if c[0] != x: break
    pre.append(c); x = c[1]
gaps = set(g for g in G if g[1] <= x)
for a, b in zip(pre, pre[1:]):
    gaps.add((a[3], b[2], b[2] - a[3]))
mx_inside = max(c[4] for c in pre)
print("contiguous coverage [0, %d); sums of two squares in [1, %d): %d" % (x, x, sum(c[6] for c in pre)))
print("largest gap inside chunks:", mx_inside)
rec = 0
for g in sorted(gaps):
    if g[2] > rec:
        rec = g[2]
        if rec >= 100: print("record gap %d after %d (next %d)" % (g[2], g[0], g[1]))
print("max gap with both ends below %d: %d" % (x, rec))

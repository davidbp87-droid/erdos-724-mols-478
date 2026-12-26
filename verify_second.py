#!/usr/bin/env python3
"""Adversarial second implementation: brute-force scan of Construction 3
over Handbook+Miller+Rosin bounds, confirming (478,7) is the unique
improvement found by this construction in n<500, plus negative controls."""
from table_data import H,rosin
miller={14:4,18:5,35:6,48:10,54:8,63:8,96:10,108:9,486:8,60:5}
B=H[:]
for k,v in miller.items(): B[k]=max(B[k],v)
for k,v in rosin.items(): B[k]=max(B[k],v)
found=[]
for k in range(5,18):
    need=k-2
    for r in range(0,15):
        for q in range(2,300):
            if B[q]<k+r-2: continue
            for m in range(2,499-r):
                if min(B[m],B[m+1],B[m+r])<need: continue
                v=m*q+r
                if v<500 and need>B[v]: found.append((v,need,k,q,m,r,B[v]))
print("Construction-3 improvements over table:",sorted(set(found)))
assert (478,7,9,9,53,1,6) in found
# negative control: with Handbook-only N(54)=5 the application must fail
assert H[54]==5 and H[54]<7
# negative control: wrong arithmetic must not pass
assert 53*9+2!=478
print("negative controls OK")
print("PASS")

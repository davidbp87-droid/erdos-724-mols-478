#!/usr/bin/env python3
"""Check the Construction-3 parameter application for N(478)>=7.
This checks arithmetic and cited input bounds; the construction itself is
Wojtas Lemma 2.1 as stated as Construction 3 in Miller-Abel-Valkov-Fraser
2024. It does not re-prove that lemma."""
from table_data import H,N,rosin
miller={14:4,18:5,35:6,48:10,54:8,63:8,96:10,108:9,486:8,60:5}
B=H[:]
for k,v in miller.items(): B[k]=max(B[k],v)
for k,v in rosin.items(): B[k]=max(B[k],v)
k,r,q,m=9,1,9,53
assert m*q+r==478
# TD(k+r,q)=TD(10,9): need N(9)>=8
assert B[9]>=8, B[9]
# TD(k,m+x), x=0,1,r: TD(9,53), TD(9,54): need N>=7
assert B[53]>=7 and B[54]>=7, (B[53],B[54])
# table value at 478 before this consequence
assert B[478]==6, B[478]
print(f"inputs: N(9)>={B[9]} (TD(10,9)), N(53)>={B[53]} (TD(9,53)), N(54)>={B[54]} (TD(9,54))")
print("Construction 3 => TD(9,478) => N(478)>=7, table value was 6")
print("PASS")

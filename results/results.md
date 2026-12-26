# Results #724 (2026-12-26)

N(478) >= 7 (seven mutually orthogonal Latin squares of order 478 exist),
improving the table value 6 in Miller–Abel–Valkov–Fraser 2024 Table 1
(478 is listed there among orders whose best bound is 6) and not among
Rosin's 33 improved orders (arXiv:2611.16299).

Proof: Wojtas Construction 3 (Miller et al. 2024, Construction 3):
TD(k+r,q) + TD(k,m+x) for x=0,1,r => TD(k,mq+r).
Take k=9, r=1, q=9, m=53: mq+r=478.
Inputs: TD(10,9) since N(9)=8; TD(9,53) since 53 is prime, N(53)=52;
TD(9,54) since N(54)>=8 (Miller et al. 2024 underlined update; Rosin
improves to >=9). Hence TD(9,478), i.e. 7 MOLS of order 478.

No explicit squares are included; existence follows from the cited
construction and cited input bounds. Cyclic difference-matrix annealing
at n=77 (old bound 6) reached collision cost 217 in 30 s and found nothing;
no claim is made there.

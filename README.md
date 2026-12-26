# Erdős #724 — MOLS: N(478) >= 7 by a recursive construction

N(n) is the maximum number of mutually orthogonal Latin squares (MOLS) of
order n. Erdős asked whether N(n) >> n^{1/2}. This package gives one finite
lower-bound improvement; it does not address the asymptotic question.

## Claim

**N(478) >= 7**, improving the value 6 in the 2024 table of
Miller–Abel–Valkov–Fraser (478 appears in their Lemma 1 list C7 of orders
whose best current lower bound is 6) and not among the 33 orders improved
by Rosin (arXiv:2611.16299, 12 Nov 2026).

Proof. A TD(k,n) transversal design is equivalent to k-2 MOLS of order n.
Construction 3 of Miller–Abel–Valkov–Fraser 2024 (Wojtas, Lemma 2.1):
if TD(k+r,q) and TD(k,m+x) for x=0,1,r exist, then TD(k,mq+r) exists.
Apply with k=9, r=1, q=9, m=53, so mq+r=478:

- TD(10,9): N(9)=8 (finite field GF(9)).
- TD(9,53): 53 is prime, N(53)=52 >= 7.
- TD(9,54): N(54) >= 8 by the underlined update in Miller et al. 2024
  (Handbook value was 5); Rosin 2026 improves this to N(54) >= 9.

Therefore TD(9,478) exists, i.e. seven MOLS of order 478.

`verify.py` checks the arithmetic and cited input bounds against the
transcribed Handbook table plus Miller/Rosin updates (`table_data.py`).
`verify_second.py` independently scans all Construction-3 parameters for
n<500 and confirms (478,7) is the unique improvement this construction
gives over that table, with negative controls (Handbook-only N(54)=5 makes
the application fail). Neither script re-proves Wojtas's lemma or the cited
input bounds, and no explicit squares are included.

## Prior work and novelty caveats (honest declaration)

This problem is NOT untouched. Located prior work, searches dated
2026-12-26 (not priority proofs):

- OEIS A001438: terms only for n=2..9; Links checked 2026-12-26, no
  extended b-file.
- Miller–Abel–Valkov–Fraser, "Implementing the MOLS Table for n Up to 500",
  Symmetry 16(12):1678 (2024), DOI 10.3390/sym16121678: Table 1 value
  N(478)>=6; underlined updates include N(54)>=8.
- Rosin, arXiv:2611.16299 (12 Nov 2026): improved bounds at 33 orders
  (22,45,50,54,60,72,74,78,80,85,90,92,96,98,144,162,175,183,192,207,225,
  288,324,328,335,427,430,442,456,469,482,486,494), including N(54)>=9;
  478 is not among them. A Lean formalisation of those 33 bounds was
  registered 2026-11-29 (Palomar PALOMAR-2026-11-29-000033).
- Erdős Problem a Day working report 2026-07-27 (literature audit,
  f(108)>=9); no EPAD submission for #724 was located on 2026-12-26.
- Zenodo Dec-2026 order-12 MOLS concentration notes (Yi Yu) were located;
  they do not give a lower bound at 478. Abel–Miller–Valkov Oct 2026 IMOLS
  table update (v<=100) was noted; no N(478)>=7 was located there.
- Targeted searches 2026-12-26 for N(478)/seven MOLS of order 478 located
  no such claim. Caveat: a recursive consequence like this may already be
  known to specialists without appearing in the table (the AI Science
  Tracker baseline note explicitly warns of this). Novelty is claimed only
  relative to the 2024 table + Rosin 33 orders and sources located on
  2026-12-26.

## Reproduce

    python3 verify.py
    python3 verify_second.py

Both print PASS. Clean-copy check in results/clean_copy.txt.

## Disclosure

David Balsa <davidbp87@gmail.com> authorised this work but did not
personally check the mathematics. AI assistance: Muse (Meta) Spark 1.3.
No peer review. Intended repository: erdos-724-mols-478 under
github.com/davidbp87-droid. Not published/emailed at packaging.

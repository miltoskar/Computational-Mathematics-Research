# A Certified 34-Digit Prime in a Cyclic Degree-Four Elliptic-Curve Isogeny

Author: Miltiadis Karazoupis
Independent Researcher · miltos.karazoupis@gmail.com
ORCID: [0009-0009-1778-6728](https://orcid.org/0009-0009-1778-6728)

**DOI:** [10.5281/zenodo.25867180](https://doi.org/10.5281/zenodo.25867180)

## Abstract

An exact arithmetic investigation of cyclic degree-four isogenies between the reductions of the elliptic curves y² = x³ + x + 1 and y² = x³ + 2x + 1 identifies two exceptional primes above 3 of good reduction: 587 and the 34-digit prime 1530217562174097952124007998525899. At the large prime the isogeny descends to its prime field; at 587 the minimum cyclic-isogeny extension degree is two. A polynomial resultant and an independent classical modular-polynomial evaluation establish the exact classification. Recursive deterministic Lucas certificates prove primality. Independent Python and C++/GMP computations agree across 5,157 rows.

**Keywords:** elliptic curves; cyclic isogenies; prime numbers; modular polynomials; resultants; primality certificates; computational mathematics.

## Result

**P = 1530217562174097952124007998525899**

For primes p > 3 excluding 31 and 59, the reductions of these two elliptic curves admit a geometric cyclic degree-four isogeny exactly when p = 587 or p = P. The resultant is 898237708996195497896792695134702713 = 587 × P.

The attached paper contains the derivation, exact field witnesses, deterministic certificate and references. The full computational evidence is in the supplementary archive. The source permits exceptional primes; the result classifies the exceptions for this explicit pair.

- [Research paper (PDF)](ARTICLE.pdf)
- [Reproducibility archive](REPRODUCIBILITY.zip)
- [Standalone primality certificate](prime_certificate.py)

## Reproduction

Unzip the supplementary archive, then run:

```sh
python prime_certificate.py
python modular_polynomial_check.py
python check.py > python-replay.csv
g++ -std=c++17 -O2 verify.cpp -lgmpxx -lgmp -o verify
./verify > cpp-replay.csv
cmp python-replay.csv cpp-replay.csv
```

The certificate and modular-polynomial evaluation use only Python's standard library. The symbolic check requires SymPy; the independently implemented C++ checker requires GMP. The exact coefficient data for Φ₄ are from [Andrew V. Sutherland's MIT database](https://math.mit.edu/~drew/modpolys/jfiles/phi_j_4.txt).

No assertion of priority for the integer itself follows from the absence of an indexed record.

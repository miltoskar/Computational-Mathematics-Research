# An Order-Two Counterexample to an Auxiliary Automorphism-Group Assertion of Lennox and Wiegold (1993)

Author: Miltiadis Karazoupis  
Independent Researcher; miltos.karazoupis@gmail.com  
ORCID: 0009-0009-1778-6728

**Document type:** Computational mathematical correction note.  
**Status:** Verified refutation of a specified auxiliary assertion; not a refutation of the classification theorem.

## Abstract

An auxiliary statement in the converse proof of Theorem 2.1 of Lennox and Wiegold (1993) asserts noncommutativity of the automorphism group of ℤ × Cₙ for n ≠ 1. We establish an explicit exception at n = 2. The automorphisms admit a finite constructive parametrization, and their composition law proves that the group is isomorphic to C₂ × C₂. This identifies a precise defect in the stated intermediate assertion and delineates its implications for the surrounding argument.

**Keywords:** automorphism groups; finite arithmetic verification; counterexample; abelian groups; MD-groups.

## 1. Target assertion

On printed p. 86 of *On a Question of Deaconescu About Automorphisms*, the authors use the auxiliary assertion that ℤ × Cₙ has a nonabelian automorphism group when n ≠ 1 [1]. The case n = 2 meets the specified numerical restriction.

## 2. Exact counterexample

Let A = ℤ × C₂ in additive coordinates (m,t), with m ∈ ℤ and t interpreted modulo two. The torsion subgroup is characteristic and its only nonidentity element must be fixed by every automorphism. The induced map on the quotient A/C₂ ≅ ℤ is multiplication by an integer unit ε = ±1.

It follows that every automorphism has the form

![f(ε,v)(m,t) = (εm, t + vm modulo 2), ε = ±1, v = 0 or 1.](equations/equation-01.png)

Conversely, each of these four explicit maps is an automorphism. Their composition satisfies

![f(ε,v) composed with f(η,w) = f(εη,(w+vη) mod 2) = f(εη,(v+w) mod 2).](equations/equation-02.png)

Since η ≡ 1 (mod 2), this law is symmetric in the two parameter pairs. Every element has order dividing two and the four maps are distinct. Hence

![Aut(ℤ × C₂) ≅ C₂ × C₂.](equations/equation-03.png)

which is abelian. This contradicts the auxiliary assertion at n = 2.

## 3. Scope and reproducibility

The finite composition table contains sixteen ordered pairs of maps. Two independent exact implementations, Python and C++ integer arithmetic, construct and verify all sixteen entries, additionally checking the action on both residues and signed input integers. The finite computations corroborate the complete parametrization; the displayed algebra proves the identity for every integer input.

The counterexample does not establish that the group A is itself an MD-group, nor does it refute Theorem 2.1. In the surrounding torsion-exclusion argument, other hypotheses concerning the normalizer-induced actions are relevant. The 1994 sequel [2], printed p. 62, employs a related torsion-exclusion argument using a shear automorphism and a normal infinite cyclic subgroup under different surrounding conditions; it does not explicitly identify the order-two exception in [1]. The transfer of that argument, and the complete theorem-level repair, are separate questions. No novelty or priority claim about the elementary automorphism-group computation is made here.

## References

[1] J. C. Lennox and J. Wiegold, “On a Question of Deaconescu About Automorphisms,” *Rendiconti del Seminario Matematico della Università di Padova* 89 (1993), 83–86, [printed p. 86](https://www.numdam.org/item/RSMUP_1993__89__83_0.pdf#page=5).

[2] H. Smith and J. Wiegold, “On a Question of Deaconescu About Automorphisms. II,” *Rendiconti del Seminario Matematico della Università di Padova* 91 (1994), 61–64, [printed p. 62](https://www.numdam.org/article/RSMUP_1994__91__61_0.pdf#page=3).

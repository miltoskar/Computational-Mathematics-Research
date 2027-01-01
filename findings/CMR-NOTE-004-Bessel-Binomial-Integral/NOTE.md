# A Sign Error in Bessel's Integral for Euler's Constant (1876 Edition)

Author: Miltiadis Karazoupis  
Independent Researcher; miltos.karazoupis@gmail.com  
ORCID: 0009-0009-1778-6728

## Abstract

The continuation of the Euler-constant calculation on p. 338 of the 1876 collected edition of F. W. Bessel's 1812 study of the logarithmic integral prints a positive sign before an integral whose value is the negative harmonic number. The literal expression therefore diverges to negative infinity, whereas the next displayed line gives the convergent difference between a harmonic number and a logarithm. We establish the exact integral evaluation, exhibit a finite rational witness to the sign inconsistency, and identify the one-sign correction required by the adjacent calculation.

**Keywords:** Euler–Mascheroni constant; harmonic numbers; binomial integral; arithmetic correction; Bessel.

## 1. Statement under scrutiny

The continuation at the bottom of p. 338, §13, of the inspected collected edition [1] begins with the expression

![C = −log m + integral from 0 to m of [(1−x/m)ᵐ−1]/x dx.](equations/equation-01.png)

Here m is a positive integer in the binomial expression. The subsequent displayed lines express the same quantity as

![Hₘ − log m, Hₘ = sum of 1/k from k=1 to m.](equations/equation-02.png)

We scrutinize the equality of these two expressions, not the existence or value of Euler's constant itself.

## 2. Exact evaluation

Write

![Iₘ = integral from 0 to m of [(1−x/m)ᵐ−1]/x dx.](equations/equation-03.png)

The singularity at zero is removable. Substitution t = x/m followed by the finite geometric identity gives

![Iₘ = negative integral from 0 to 1 of [1−(1−t)ᵐ]/t dt = negative integral of the sum of (1−t)ᵏ from k=0 to m−1, dt = −Hₘ.](equations/equation-04.png)

Thus the printed plus sign gives −log m − Hₘ, rather than the subsequent expression Hₘ − log m.

At m = 1, the printed integral reduces to the integral of the constant −1 over [0,1]. Since log 1 = 0, the first expression gives −1 and the subsequent expression gives +1. The discrepancy for all positive integers is

![(−log m + Iₘ) − (Hₘ − log m) = −2Hₘ ≠ 0.](equations/equation-05.png)

## 3. Corrected limit and verification

The required sign before the integral is negative. With this correction,

![Limit as m tends to infinity of [−log m − Iₘ] = limit of (Hₘ − log m) = γ.](equations/equation-06.png)

The literal positive-sign expression tends to negative infinity because log m → ∞ and Hₘ > 0. No moving-domain approximation is required to establish the exact integral identity.

Python integrates the binomial polynomial term by term using rational arithmetic; C++/GNU MP independently evaluates the finite geometric decomposition. The 256 matching exact rows for 1 ≤ m ≤ 256 include the finite witness, the integral, and the difference between the two lines. The general evaluation does not depend on extrapolation from those rows.

The discrepancy is localized to the printed sign in the 1876 edition. The corrected Euler-constant limit is classical; no historical priority or attribution to the original 1812 printing is asserted.

## Reference

[1] F. W. Bessel, “Untersuchung der durch das Integral … ausgedrückten transcendenten Function,” Königsberger Archiv für Naturwissenschaft und Mathematik, vol. 1 (1812), reprinted in *Abhandlungen von Friedrich Wilhelm Bessel*, vol. 2, Leipzig, 1876, article 108, §13, pp. 337–338, continuation at the foot of p. 338. ETH-Bibliothek Zürich, Rar 1461. [Digitized primary source, printed p. 338](https://www.e-rara.ch/download/pdf/4583364.pdf#page=10); [collected volume](https://doi.org/10.3931/e-rara-14628).

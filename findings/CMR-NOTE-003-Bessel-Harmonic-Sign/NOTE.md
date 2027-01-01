# A Final-Term Sign Error in Bessel's Harmonic-Number Identity (1876 Edition)

Author: Miltiadis Karazoupis  
Independent Researcher; miltos.karazoupis@gmail.com  
ORCID: 0009-0009-1778-6728

## Abstract

The harmonic-number transformation printed in the footnote to §13, p. 337 of the 1876 collected edition of F. W. Bessel's 1812 study of the logarithmic integral contains a final-term sign opposite to that required by the alternating binomial expansion. An exact rational counterexample is exhibited at r = 5, where the printed expression gives 113/60 instead of 137/60. The discrepancy for every integer r ≥ 5 is established algebraically, and the corrected classical identity is independently verified using exact rational arithmetic.

**Keywords:** harmonic numbers; binomial coefficients; arithmetic counterexample; printed sign error; Bessel.

## 1. Statement under scrutiny

Let Hᵣ = sum of 1/j from j = 1 to r for a positive integer r. In the footnote to §13, p. 337 of the inspected 1876 collected edition [1], the displayed transformation reads, in modern notation,

![Hᵣ = r(1 − (r−1)/2² + binomial(r−1,2)/3² − binomial(r−1,3)/4² + … + (−1)ʳ/r²).](equations/equation-01.png)

The final term explicitly bears the sign (−1)ʳ. We consider r ≥ 5, so the final term is distinct from the explicitly printed initial terms.

## 2. Arithmetic witness

At r = 5 the harmonic number is

![H₅ = 1 + 1/2 + 1/3 + 1/4 + 1/5 = 137/60.](equations/equation-02.png)

The literal right-hand side of the printed identity is instead

![5(1 − 4/4 + 6/9 − 4/16 − 1/25) = 113/60.](equations/equation-03.png)

The difference, printed minus correct, is −2/5. All quantities in this counterexample are exact rational numbers.

## 3. Corrected identity and general discrepancy

The finite geometric sum and the binomial theorem give

![Hᵣ equals integral from 0 to 1 of [1 − (1−t)ʳ]/t dt, equal to sum from j=1 to r of (−1) to power j−1 times binomial(r,j)/j.](equations/equation-04.png)

Indeed, the integrand is the polynomial the sum of (1−t)ᵏ from k = 0 to r−1, whose integral is Hᵣ. Since j × binomial(r,j) = r × binomial(r−1,j−1), the exact identity is

![Hᵣ = r times sum from j=1 to r of (−1) to power j−1 times binomial(r−1,j−1)/j².](equations/equation-05.png)

Consequently the last term inside the brackets must have sign (−1) to the power r−1. Denote the literal printed expression by Pᵣ. Replacing only the last sign yields

![Pᵣ − Hᵣ = 2(−1)ʳ/r ≠ 0, r ≥ 5.](equations/equation-06.png)

## 4. Verification and scope

The attached Python and C++/GNU MP implementations independently verify the corrected identity for 1 ≤ r ≤ 256 and the printed discrepancy for 5 ≤ r ≤ 256. The general derivation above establishes the discrepancy for every integer r ≥ 5, independently of the finite comparison.

The defect concerns the final sign in the specific inspected printed edition. The harmonic transformation with the corrected sign is classical. Neither a defect in the original 1812 printing nor historical priority for the correction is asserted.

## Reference

[1] F. W. Bessel, “Untersuchung der durch das Integral … ausgedrückten transcendenten Function,” Königsberger Archiv für Naturwissenschaft und Mathematik, vol. 1 (1812), reprinted in *Abhandlungen von Friedrich Wilhelm Bessel*, vol. 2, Leipzig, 1876, article 108, §13, p. 337, footnote. ETH-Bibliothek Zürich, Rar 1461. [Digitized primary source, printed p. 337](https://www.e-rara.ch/download/pdf/4583364.pdf#page=9); [collected volume](https://doi.org/10.3931/e-rara-14628).

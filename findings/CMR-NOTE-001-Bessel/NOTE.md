# A Counterexample to a Moving-Domain Exponential Limit in Bessel's 1812 Article (1876 Edition)

Author: Miltiadis Karazoupis  
Independent Researcher; miltos.karazoupis@gmail.com  
ORCID: 0009-0009-1778-6728

**Document type:** Computational mathematical correction note.  
**Status:** Verified source-edition-specific result.

## Abstract

The fixed-variable exponential limit is not, in general, transferable to a sequence of arguments approaching the moving boundary of its domain. In §13, p. 337 of the 1876 collected edition of F. W. Bessel's 1812 study of the logarithmic integral, an extension to increasing real arguments subject only to the restriction x < 2m is stated. We exhibit an explicit arithmetic sequence satisfying this restriction for which the binomial expression does not converge to zero. We establish the exact criterion for absolute vanishing on the stated domain and distinguish this defect from the validity of the ordinary fixed-variable limit and the narrower integration range used in the argument.

**Keywords:** exponential limit; moving domain; arithmetic counterexample; Bessel; logarithmic integral.

## 1. Statement under scrutiny

The last paragraph of §13 on the printed page 337 extends the fixed-variable replacement of (1 − x/m)ᵐ by e⁻ˣ to increasing x, on the basis that x < 2m implies the base has magnitude less than one. The primary source is the 1876 collected edition [1]. We examine the literal absolute-limit implication:

![0 < xₘ < 2m, xₘ → ∞ implies lim as m → ∞ of (1 − xₘ/m)ᵐ = 0.](equations/equation-01.png)

## 2. Constructive counterexample

For each integer m ≥ 2, define

![xₘ = 2m − 1.](equations/equation-02.png)

Both hypotheses hold exactly. However,

![(1 − xₘ/m)ᵐ = (−1)ᵐ(1 − 1/m)ᵐ.](equations/equation-03.png)

Its magnitude converges to e⁻¹, while e⁻⁽²ᵐ⁻¹⁾ converges to zero. Consequently, the difference does not converge to zero in absolute value.

The obstruction is also verifiable without numerical approximation of the exponential. From the binomial expansion,

![(1 + 1/(m − 1))^(m−1) = Σ from k = 0 to m − 1 of binomial(m−1,k)/(m−1)ᵏ ≤ Σ from k = 0 to m − 1 of 1/k! < 3.](equations/equation-04.png)

As m/(m − 1) ≤ 2, this implies

![((m−1)/m)ᵐ > 1/6.](equations/equation-05.png)

This strict, uniform bound supplies a witness to nonvanishing for every m ≥ 2, not merely a finite numerical observation.

## 3. Correct domain condition

Define dₘ = min(xₘ, 2m − xₘ) on 0 < xₘ < 2m. Then

![|1 − xₘ/m|ᵐ = (1 − dₘ/m)ᵐ ≤ e raised to the power −dₘ.](equations/equation-06.png)

Therefore dₘ → ∞ suffices for absolute vanishing. Conversely, if dₘ stays bounded along a subsequence by D, the magnitude is bounded below along that subsequence by (1 − D/m)ᵐ, which tends to e⁻ᴰ > 0. Thus dₘ → ∞ is necessary as well as sufficient. The condition xₘ → ∞ alone is insufficient; the distance to the upper boundary must also diverge.

## 4. Scope and reproducibility

An exact rational Python check and an independent GNU MP integer-power check verify the bound and sign for 2 ≤ m ≤ 256. The accompanying scripts and matched outputs record 255 witness rows; the analytic bound above establishes the result without extrapolation from that range.

The counterexample refutes the literal unrestricted moving-domain assertion in the inspected printed edition. It neither refutes the ordinary fixed-variable exponential limit nor establishes a failure on the narrower range 0 ≤ x ≤ m actually used for integration. It does not imply that the final logarithmic-integral identity is false. Attribution of the defect to the original 1812 printing rather than its later edition, and historical priority for the elementary correction, are not asserted.

## Reference

[1] F. W. Bessel, “Untersuchung der durch das Integral … ausgedrückten transcendenten Function,” Königsberger Archiv für Naturwissenschaft und Mathematik, vol. 1 (1812), reprinted in *Abhandlungen von Friedrich Wilhelm Bessel*, vol. 2, Leipzig, 1876, article 108, §13, p. 337. ETH-Bibliothek Zürich, Rar 1461. [Digitized primary source, printed p. 337](https://www.e-rara.ch/download/pdf/4583364.pdf#page=9); [collected volume](https://doi.org/10.3931/e-rara-14628).

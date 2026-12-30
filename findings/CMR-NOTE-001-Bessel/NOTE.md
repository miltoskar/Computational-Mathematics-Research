# A Counterexample to a Moving-Domain Exponential Limit in Bessel's 1812 Article (1876 Edition)

Author: Miltiadis Karazoupis  
Independent Researcher; miltos.karazoupis@gmail.com  
ORCID: 0009-0009-1778-6728

**Document type:** Computational mathematical correction note.  
**Status:** Verified source-edition-specific result.

## Abstract

The fixed-variable exponential limit is not, in general, transferable to a sequence of arguments approaching the moving boundary of its domain. In §13, p. 337 of the 1876 collected edition of F. W. Bessel's 1812 study of the logarithmic integral, an extension to increasing real arguments subject only to the restriction $x < 2m$ is stated. We exhibit an explicit arithmetic sequence satisfying this restriction for which the binomial expression does not converge to zero. We establish the exact criterion for absolute vanishing on the stated domain and distinguish this defect from the validity of the ordinary fixed-variable limit and the narrower integration range used in the argument.

**Keywords:** exponential limit; moving domain; arithmetic counterexample; Bessel; logarithmic integral.

## 1. Statement under scrutiny

The last paragraph of §13 on the printed page 337 extends the fixed-variable replacement of $(1-x/m)^m$ by $e^{-x}$ to increasing $x$, on the basis that $x < 2m$ implies the base has magnitude less than one. The primary source is the 1876 collected edition [1]. We examine the literal absolute-limit implication:

$$
0 < x_m < 2m,\qquad x_m\to\infty\quad\Longrightarrow\quad\lim_{m\to\infty}\left(1-\frac{x_m}{m}\right)^m=0.
$$

## 2. Constructive counterexample

For each integer $m\ge2$, define

$$
x_m=2m-1.
$$

Both hypotheses hold exactly. However,

$$
\left(1-\frac{x_m}{m}\right)^m =(-1)^m\left(1-\frac{1}{m}\right)^m.
$$

Its magnitude converges to $e^{-1}$, while $e^{-(2m-1)}$ converges to zero. Consequently, the difference does not converge to zero in absolute value.

The obstruction is also verifiable without numerical approximation of the exponential. From the binomial expansion,

$$
\left(1+\frac{1}{m-1}\right)^{m-1} =\sum_{k=0}^{m-1}\frac{\binom{m-1}{k}}{(m-1)^k} \le\sum_{k=0}^{m-1}\frac{1}{k!} < 3.
$$

As $m/(m-1)\le2$, this implies

$$
\left(\frac{m-1}{m}\right)^m > \frac{1}{6}.
$$

This strict, uniform bound supplies a witness to nonvanishing for every $m\ge2$, not merely a finite numerical observation.

## 3. Correct domain condition

Define $d_m=\min(x_m,2m-x_m)$ on $0 < x_m < 2m$. Then

$$
\left|1-\frac{x_m}{m}\right|^m =\left(1-\frac{d_m}{m}\right)^m \le e^{-d_m}.
$$

Therefore $d_m\to\infty$ suffices for absolute vanishing. Conversely, if $d_m$ stays bounded along a subsequence by $D$, the magnitude is bounded below along that subsequence by $(1-D/m)^m$, which tends to $e^{-D}>0$. Thus $d_m\to\infty$ is necessary as well as sufficient. The condition $x_m\to\infty$ alone is insufficient; the distance to the upper boundary must also diverge.

## 4. Scope and reproducibility

An exact rational Python check and an independent GNU MP integer-power check verify the bound and sign for $2\le m\le256$. The accompanying scripts and matched outputs record 255 witness rows; the analytic bound above establishes the result without extrapolation from that range.

The counterexample refutes the literal unrestricted moving-domain assertion in the inspected printed edition. It neither refutes the ordinary fixed-variable exponential limit nor establishes a failure on the narrower range $0\le x\le m$ actually used for integration. It does not imply that the final logarithmic-integral identity is false. Attribution of the defect to the original 1812 printing rather than its later edition, and historical priority for the elementary correction, are not asserted.

## Reference

[1] F. W. Bessel, “Untersuchung der durch das Integral … ausgedrückten transcendenten Function,” Königsberger Archiv für Naturwissenschaft und Mathematik, vol. 1 (1812), reprinted in *Abhandlungen von Friedrich Wilhelm Bessel*, vol. 2, Leipzig, 1876, article 108, §13, p. 337. ETH-Bibliothek Zürich, Rar 1461. [Digitized primary source, printed p. 337](https://www.e-rara.ch/download/pdf/4583364.pdf#page=9); [collected volume](https://doi.org/10.3931/e-rara-14628).

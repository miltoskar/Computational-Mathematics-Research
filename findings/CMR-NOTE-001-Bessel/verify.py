from fractions import Fraction
from itertools import product
# Bessel moving-domain counterexample: exact finite rational witness family,
# with analytic lower bound for all m proved in accompanying note.
for m in range(2,257):
    x=2*m-1
    v=Fraction(m-x,m)**m
    assert 0<x<2*m and abs(v)>Fraction(1,6)
    assert (v<0)==(m%2==1)
    print("B",m,x,int(v<0),int(abs(v)>Fraction(1,6)),sep=",")

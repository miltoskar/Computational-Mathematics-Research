from fractions import Fraction as Q
from math import comb
H=Q(0)
for m in range(1,257):
    H+=Q(1,m)
    I=sum((Q((-1)**k*comb(m,k),k) for k in range(1,m+1)),Q(0))
    assert I==-H
    print(m,H,I,I-H,sep=',')

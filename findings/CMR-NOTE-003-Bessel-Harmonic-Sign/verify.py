from fractions import Fraction as Q
from math import comb
H=Q(0)
for r in range(1,257):
    H+=Q(1,r)
    correct=sum((Q(r*(-1)**(j-1)*comb(r-1,j-1),j*j) for j in range(1,r+1)),Q(0))
    assert H==correct
    if r>=5:
        printed=sum((Q(r*(-1)**(j if j==r else j-1)*comb(r-1,j-1),j*j) for j in range(1,r+1)),Q(0))
        assert printed-H==Q(2*(-1)**r,r)
        print(r,H,printed,printed-H,sep=',')

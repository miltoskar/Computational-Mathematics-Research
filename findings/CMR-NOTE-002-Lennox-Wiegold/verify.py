from itertools import product
# Automorphisms of Z x C2 map generators a=(1,0), t=(0,1).
# Exact group law on four possible maps using the parameters (eps,v).
maps=list(product((-1,1),(0,1)))
def compose(a,b):return a[0]*b[0],(a[1]*b[0]+b[1])%2
for a,b in product(maps,repeat=2):
    c=compose(a,b);assert c==compose(b,a) and c in maps
    for m,t in product(range(-8,9),(0,1)):
        f=lambda s,z:(s[0]*z[0],(z[1]+s[1]*z[0])%2)
        assert f(a,f(b,(m,t)))==f(c,(m,t))
    print("L",*a,*b,*c,sep=",")

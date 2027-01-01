"""Standalone deterministic Lucas certification; standard library only."""
from math import gcd,isqrt,prod
P=1530217562174097952124007998525899
records=[
 (17644553,3,{2:3,47:1,167:1,281:1}),
 (4660951181432363105117,2,{2:2,37:1,71:1,1489:1,4079:1,4139:1,17644553:1}),
 (137796360727866382839678989,2,{2:2,19:1,389:1,4660951181432363105117:1}),
 (85012086787449886229111555473661,2,{2:2,5:1,109:1,283:1,137796360727866382839678989:1}),
 (P,2,{2:1,3:2,85012086787449886229111555473661:1})]
proven=set()
for q in sorted({q for _,_,f in records for q in f if q<10000}|{587}):
 assert q>=2 and all(q%d for d in range(2,isqrt(q)+1));proven.add(q)
 print('trial prime',q)
for n,a,f in records:
 assert all(q in proven for q in f) and prod(q**e for q,e in f.items())==n-1
 assert pow(a,n-1,n)==1
 for q in f:assert gcd(pow(a,(n-1)//q,n)-1,n)==1
 proven.add(n);print('Lucas prime',n,'witness',a)
assert P in proven and len(str(P))==34
print('CERTIFIED PRIME:',P)

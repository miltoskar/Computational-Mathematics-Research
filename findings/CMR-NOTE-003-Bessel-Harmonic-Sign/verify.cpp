#include <gmpxx.h>
#include <iostream>
using namespace std;
int main(){mpq_class h=0;for(unsigned r=1;r<=256;r++){h+=mpq_class(1,r);mpq_class s=0; for(unsigned j=1;j<=r;j++){mpz_class b;mpz_bin_uiui(b.get_mpz_t(),r,j);if(j%2==0)b=-b;mpq_class q(b,mpz_class(j));q.canonicalize();s+=q;}if(s!=h)return 1;if(r>=5){mpq_class last=mpq_class(r%2?1:-1,r);last.canonicalize();mpq_class p=s-2*last,d=p-h;if(d!=-2*last||d==0)return 2;cout<<r<<','<<h<<','<<p<<','<<d<<"\n";}}}

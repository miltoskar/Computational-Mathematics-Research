#include <gmpxx.h>
#include <iostream>
using namespace std;
int main(){for(unsigned m=1;m<=256;m++){mpq_class h=0,integral=0;for(unsigned k=1;k<=m;k++)h+=mpq_class(1,k);for(unsigned k=0;k<m;k++){mpq_class q(-1,k+1);q.canonicalize();integral+=q;}if(integral!=-h)return 1;cout<<m<<','<<h<<','<<integral<<','<<integral-h<<"\n";}}

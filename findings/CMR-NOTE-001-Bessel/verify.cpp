#include <gmpxx.h>
#include <iostream>
#include <cassert>
using namespace std;
int main(){for(unsigned m=2;m<=256;m++){mpz_class a,b;mpz_ui_pow_ui(a.get_mpz_t(),m-1,m);mpz_ui_pow_ui(b.get_mpz_t(),m,m);assert(6*a>b);cout<<"B,"<<m<<','<<2*m-1<<','<<m%2<<",1\n";}}

#include <gmpxx.h>
#include <iostream>
#include <cassert>
using namespace std;
int main(){for(int e:{-1,1})for(int v:{0,1})for(int f:{-1,1})for(int w:{0,1}){
 int c=e*f,d=(v+w)%2;for(int z=-8;z<=8;z++)for(int t=0;t<=1;t++){auto parity=[](int n){return (n%2+2)%2;};assert(e*(f*z)==c*z&&parity(parity(t+w*z)+v*f*z)==parity(t+d*z));assert(f*(e*z)==c*z&&parity(parity(t+v*z)+w*e*z)==parity(t+d*z));}
 cout<<"L,"<<e<<','<<v<<','<<f<<','<<w<<','<<c<<','<<d<<'\n';}}

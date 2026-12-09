// Exact finite ingredient checks for the collision-weighted gain bootstrap.
// These computations do not verify the large-d entropy tail.
// Build: g++ -O2 -std=c++17 thorp_gain_bootstrap_audit.cpp -o audit
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>
using I=boost::multiprecision::cpp_int;
using U=std::uint64_t;
I power(I x,int n){I y=1;for(;n;n>>=1,x*=x)if(n&1)y*=x;return y;}
struct RootStats{int m=-1, count=0,sumK=0,sumJ=0;U weightedJ=0;};
struct FB{U nf;std::vector<U> q,s;};
std::map<int,FB> cache;
FB moments(int d){
 if(cache.count(d))return cache.at(d);
 int N=1<<d,H=N/2;U nf=U(1)<<H;FB o{nf,std::vector<U>(N+1),std::vector<U>(N+1)};
 for(U f=0;f<nf;++f){
  std::vector<int> p(N),len(N),seen(N);
  for(int x=0;x<N;++x)p[x]=((x&(H-1))<<1)|((x>>(d-1))^((f>>(x&(H-1)))&1));
  for(int x=0;x<N;++x)if(!seen[x]){std::vector<int> cy;int y=x;do{seen[y]=1;cy.push_back(y);y=p[y];}while(y!=x);o.q[cy.size()]+=cy.size();for(int z:cy)len[z]=cy.size();}
  for(int x=0;x<N;++x){int y=x;for(int h=1;h<len[x];++h){y=p[y];if(y==(x^H))++o.s[h];}}
 }
 for(int h=1;h<=N;++h)assert(o.s[h]<=o.q[h]);
 cache[d]=o;return o;
}
U rotate(U w,int r){return(w>>1)|((w&1)<<(r-1));}
void single(int d,int r){
 assert(r>2*d&&r<25);int N=1<<d,H=N/2,n=r-d;U total=U(1)<<r;
 std::map<U,RootStats> groups;std::vector<U> mass(r+1),wmass(r+1),forcedJ(r+1),gain(r+1);U openJ=0,valid=0;
 for(U w=0;w<total;++w){
  auto bit=[&](int i){return int((w>>(i%r))&1);};
  std::vector<int> W(r),V(r),z(r);
  for(int i=0;i<r;++i){int x=0;for(int k=0;k<d;++k)x=(x<<1)|bit(i+k);W[i]=x;V[i]=x&(H-1);z[i]=bit(i)^bit(i+d);}
  std::vector<int> tab(H,-1),states(N);bool consistent=true,distinct=true;int j0=0;
  for(int i=0;i<n;++i){if(tab[V[i]]<0)tab[V[i]]=z[i];else{++j0;consistent&=tab[V[i]]==z[i];}}
  for(int i=0;i<=n;++i){distinct&=!states[W[i]];states[W[i]]=1;}
  if(consistent&&distinct)openJ+=U(j0)*(U(1)<<j0);
  std::fill(states.begin(),states.end(),0);bool A=true;for(int x:W){A&=!states[x];states[x]=1;}if(!A)continue;
  ++valid;std::fill(tab.begin(),tab.end(),-1);int m=0,J=0,K=0;
  for(int i=0;i<r;++i){if(tab[V[i]]>=0){assert(tab[V[i]]==z[i]);++m;if(i<n)++J;else++K;}else tab[V[i]]=z[i];}
  assert(J+K==m&&K<=d&&m<=r/2);
  mass[m]+=U(1)<<m;wmass[m]+=U(m)*(U(1)<<m);forcedJ[m]+=U(J)*(U(1)<<J);gain[m]+=(U(1)<<m)-(U(1)<<J);
  U canon=w,v=w;for(int k=1;k<r;++k){v=rotate(v,r);canon=std::min(canon,v);}
  auto &g=groups[canon];if(g.m<0)g.m=m;assert(g.m==m);++g.count;g.sumJ+=J;g.sumK+=K;g.weightedJ+=U(J)*(U(1)<<(d-K));
 }
 U nonzero=0;
 for(auto const& kv:groups){auto const&g=kv.second;assert(g.count==r);assert(g.sumK<=2*d*g.m);assert(g.sumJ+g.sumK==r*g.m);
  if(!g.m)continue;++nonzero;
  // Convexity E[J*2^{-K}] >= E[J]*2^{E[J]-m}; no logarithms used.
  assert(power(I(g.weightedJ),r)>=(power(I(g.sumJ),r)<<(d*r-g.sumK)));
  // Consequence using E[K] <= 2*d*m/r.
  assert(power(I(g.weightedJ),r)>=(power(I((r-2*d)*g.m),r)<<(d*(r-2*g.m))));
 }
 U M=0,F=0,G=0;int thresholds=0;
 for(int m0=1;m0<=r/2+1;++m0){int m=m0-1;M+=wmass[m];F+=forcedJ[m];G+=gain[m];
  assert(F<=openJ); // successful forced histories are a subset of ordinary valid open prefixes
  // a*M <= 2^(2*d*m0/r)*F, denominators and rational powers cleared.
  assert(power(I(r-2*d)*M,r)<=(power(I(r)*F,r)<<(2*d*m0)));
  // 1-2^{-K} <= K, averaged over roots.
  assert(I(r)*G<=I(2*d)*M);++thresholds;
 }
 bool collision=false;
 if(d<=5){auto f=moments(d);U sum=0,sumS=0;for(int h=1;h<n;++h){sum+=U(n-h)*f.q[h];sumS+=U(n-h)*f.s[h];}
  assert(I(N)*f.nf*openJ<=I(total)*sumS);assert(sumS<=sum);collision=true;
 }
 std::cout<<"{\"kind\":\"single\",\"d\":"<<d<<",\"r\":"<<r<<",\"seed_words\":"<<total<<",\"valid_roots\":"<<valid<<",\"cycles\":"<<groups.size()<<",\"nonzero_convexity_cases\":"<<nonzero<<",\"sparse_thresholds\":"<<thresholds<<",\"stopped_collision_checked\":"<<(collision?"true":"false")<<",\"passed\":true}\n";
}
void pairs(){
 int d=5,N=1<<d,H=N/2;U nf=U(1)<<H,families=0,roots=0;
 // Every feedback environment; every ordered pair with min length > 2d and total <=28.
 for(U f=0;f<nf;++f){std::vector<int>p(N),seen(N);std::vector<std::vector<int>>cy;
  for(int x=0;x<N;++x)p[x]=((x&(H-1))<<1)|((x>>(d-1))^((f>>(x&(H-1)))&1));
  for(int x=0;x<N;++x)if(!seen[x]){std::vector<int>c;int y=x;do{seen[y]=1;c.push_back(y);y=p[y];}while(y!=x);if(int(c.size())>2*d)cy.push_back(c);}
  for(int a=0;a<int(cy.size());++a)for(int b=0;b<int(cy.size());++b)if(a!=b){int r=cy[a].size(),s=cy[b].size(),L=r+s,u=std::min(r,s);if(L>28)continue;
   int R=r*s,m=-1,sumK=0,sumJ=0;U weightedJ=0;
   for(int x=0;x<r;++x)for(int y=0;y<s;++y){std::vector<int>t(H);int J=0,K=0;
    auto visit=[&](std::vector<int>const&c,int start,int begin,int end,int &count){int len=c.size();for(int i=begin;i<end;++i){int v=c[(start+i)%len]&(H-1);if(t[v]++)++count;}};
    visit(cy[a],x,0,r-d,J);visit(cy[b],y,0,s-d,J);visit(cy[a],x,r-d,r,K);visit(cy[b],y,s-d,s,K);
    if(m<0)m=J+K;assert(m==J+K&&K<=2*d);sumJ+=J;sumK+=K;weightedJ+=U(J)*(U(1)<<(2*d-K));++roots;
   }
   assert(I(u)*sumK<=I(2*d)*m*R);assert(sumJ+sumK==R*m);
   assert(power(I(weightedJ),R)>=(power(I(sumJ),R)<<(2*d*R-sumK)));
   ++families;
  }
 }
 std::cout<<"{\"kind\":\"pair\",\"d\":5,\"feedback_environments\":"<<nf<<",\"ordered_families\":"<<families<<",\"root_pairs\":"<<roots<<",\"passed\":true}\n";
}
int main(int argc,char**argv){if(argc==3){single(std::atoi(argv[1]),std::atoi(argv[2]));return 0;}
 for(auto p:std::vector<std::pair<int,int>>{{3,7},{3,8},{4,9},{4,10},{4,12},{4,14},{5,11},{5,12},{5,14},{5,16},{5,18},{6,13},{6,14},{6,16},{6,18}})single(p.first,p.second);pairs();}

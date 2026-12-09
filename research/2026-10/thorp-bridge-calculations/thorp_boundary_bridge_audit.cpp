// Exact finite checks for the two-sided boundary bridge.
// This checks finite identities and inequalities, not the asymptotic theorem.
// Build: g++ -O2 -std=c++17 thorp_boundary_bridge_audit.cpp -o audit
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_map>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>
using boost::multiprecision::cpp_int;
using U = std::uint64_t;
struct Orbit { int m=-1, roots=0, bad=0, sumK=0; U scaledBad=0; };
cpp_int ipow(cpp_int a, int n) { cpp_int b=1; for(;n;n>>=1,a*=a) if(n&1)b*=a; return b; }
U rotate_code(U b,int r) { return (b>>1)|((b&1)<<(r-1)); }
void check(int d,int r) {
  assert(r>=3*d && r<31);
  const int N=1<<d, half=N/2,t=r-2*d;
  const U total=U(1)<<r;
  U ref=0,refgood=0,mu=0,mugood=0,nu=0,nugood=0;
  U rf=0,rb=0,rc=0,rpre=0,af=0,ab=0,ao=0,aro=0;
  U valid=0;
  std::vector<U> endCounts(N*N,0);
  std::unordered_map<U,Orbit> orbits;
  for(U b=0;b<total;++b) {
    auto bit=[&](int i){return int((b>>(i%r))&1);};
    std::vector<int> W(r),V(r),Z(r);
    for(int i=0;i<r;++i) {
      int w=0;for(int j=0;j<d;++j)w=(w<<1)|bit(i+j);
      W[i]=w; V[i]=w&(half-1); Z[i]=bit(i)^bit(i+d);
    }
    auto likelihood=[&](const std::vector<int>& inds)->U {
      std::vector<int> known(half,-1); int m=0;
      for(int i:inds) { if(known[V[i]]>=0) { if(known[V[i]]!=Z[i])return 0; ++m; }
                       else known[V[i]]=Z[i]; }
      return U(1)<<m;
    };
    std::vector<int> pref,op,rev;
    for(int i=0;i<t;++i)pref.push_back(i);
    for(int i=0;i<r-d;++i)op.push_back(i);
    for(int i=t-1;i>=0;--i)rev.push_back(i);
    for(int i=r-1;i>=r-d;--i)rev.push_back(i);
    U mt=likelihood(pref),mo=likelihood(op),mr=likelihood(rev);
    ref+=mt;ao+=mo;aro+=mr; endCounts[W[0]*N+W[t]]+=mt;
    std::vector<bool> S(half,false),seen(half,false),states(N,false);
    for(int i=0;i<t;++i)S[V[i]]=true;
    bool prebad=false; for(int i=0;i<=t;++i){prebad|=states[W[i]];states[W[i]]=true;}
    bool F=false,B=false,C=false;
    seen=S; for(int i=t;i<r-d;++i){F|=seen[V[i]];seen[V[i]]=true;}
    seen=S; for(int i=r-1;i>=r-d;--i){B|=seen[V[i]];seen[V[i]]=true;}
    for(int i=t;i<r-d;++i)for(int j=r-d;j<r;++j)C|=(V[i]==V[j]);
    bool good=(!prebad&&!F&&!B&&!C);
    rf+=mt*F;rb+=mt*B;rc+=mt*C;rpre+=mt*prebad;
    af+=mo*F;ab+=mr*B;
    if(good)refgood+=mt;
    std::fill(states.begin(),states.end(),false);
    bool A=true;for(int w:W){A&=!states[w];states[w]=true;}
    if(!A){assert(!good||mt==0);continue;}
    ++valid;
    int m=0,K=0;std::fill(seen.begin(),seen.end(),false);
    for(int i=0;i<r;++i){if(seen[V[i]]){++m;if(i>=r-d)++K;}seen[V[i]]=true;}
    U mw=U(1)<<m,nw=U(1)<<(m-K);
    mu+=mw;nu+=nw;
    if(good){mugood+=mw;nugood+=nw;assert(mt==mw&&mw==nw);}
    U canon=b,rot=b;for(int j=1;j<r;++j){rot=rotate_code(rot,r);canon=std::min(canon,rot);}
    auto &o=orbits[canon];if(o.m<0)o.m=m;assert(o.m==m);
    ++o.roots;o.sumK+=K;
    if(!good){++o.bad;o.scaledBad+=(U(1)<<(d-K));}
  }
  assert(ref==total && ao==total && aro==total);
  assert(refgood==mugood && mugood==nugood);
  assert(nu<=total && nu<=mu && nu>=refgood);
  assert(nu-nugood<=total-refgood);
  assert(rf==af && rb==ab);
  U doubledTV=0,baseline=U(1)<<t;
  for(U c:endCounts)doubledTV+=(c>baseline?c-baseline:baseline-c);
  assert((doubledTV&1)==0);U tv=doubledTV/2;
  assert(rc<=tv+U(2*d*d)*(total/N));
  assert(total-refgood<=rpre+rf+rb+rc);
  U jensen=0,rootbound=0;
  for(auto &item:orbits) {
    auto &o=item.second;assert(o.roots==r);assert(o.sumK<=2*d*o.m);++rootbound;
    if(o.bad) {
      // Jensen conditional on a bad root, with all denominators cleared:
      // (sum_bad 2^(d-K))^bad >= bad^bad * 2^(d*bad-sumK).
      assert(d*o.bad>=o.sumK);
      cpp_int lhs=ipow(cpp_int(o.scaledBad),o.bad);
      cpp_int rhs=ipow(cpp_int(o.bad),o.bad) << (d*o.bad-o.sumK);
      assert(lhs>=rhs);++jensen;
    }
  }
  std::cout << "{\"d\":"<<d<<",\"r\":"<<r<<",\"words\":"<<total
    <<",\"valid_words\":"<<valid<<",\"denominator\":"<<total
    <<",\"Q_numerator\":"<<mu<<",\"forced_success_numerator\":"<<nu
    <<",\"good_mass_numerator\":"<<refgood
    <<",\"reference_forward_reuse_numerator\":"<<rf
    <<",\"reference_reverse_reuse_numerator\":"<<rb
    <<",\"reference_cross_contact_numerator\":"<<rc
    <<",\"middle_invalid_numerator\":"<<rpre
    <<",\"endpoint_TV_numerator\":"<<tv
    <<",\"root_entropy_checks\":"<<rootbound
    <<",\"conditional_Jensen_checks\":"<<jensen<<",\"passed\":true}"<<std::endl;
}
int main(int argc, char** argv){
  if(argc==3){check(std::atoi(argv[1]),std::atoi(argv[2]));return 0;}
  for(auto a:std::vector<std::pair<int,int>>{{4,12},{4,13},{4,14},{4,15},{4,16},{5,15},{5,16},{5,17},{5,18},{5,19},{5,20},{6,18},{6,19},{6,20},{7,21}})check(a.first,a.second);
}

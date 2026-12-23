#include <bits/stdc++.h>
using namespace std; typedef vector<int> V;
// input: C cols; per col: B blocks; each: k lines ids (k may be 0 for empty node, id -1). 
double LP=16,PS=30; int C; vector<vector<V>> b; mt19937 R;
V flat(const vector<V>&c){V o;for(auto&x:c)for(int l:x)o.push_back(l);return o;}
int inv(const V&a,const V&c){int p[32];fill(p,p+32,-1);for(int i=0;i<(int)c.size();i++)p[c[i]]=i;int n=0;for(int i=0;i<(int)a.size();i++)if(p[a[i]]>=0)for(int j=i+1;j<(int)a.size();j++)if(p[a[j]]>=0&&p[a[i]]>p[a[j]])n++;return n;}
// wiggle proxy: position in px
double posc(const vector<V>&c,double*p){double y=0;vector<pair<int,double>>q;for(auto&x:c){bool nd=x.size()&&x[0]==99;int k=x.size()-(nd);if(nd){double h=385;for(int i=0;i<k;i++)q.push_back({x[i+1],y+140+(i-(k-1)/2.0)*LP});y+=h;}else{q.push_back({x[0],y+PS/2});y+=PS;}}for(auto&z:q)p[z.first]=z.second-y/2;return y;}
V fl(const vector<V>&c){V o;for(auto&x:c)for(int l:x)if(l!=99)o.push_back(l);return o;}
int main(int ac,char**av){int seed=atoi(av[1]);long IT=atol(av[2]);R.seed(seed);if(ac>4){LP=atof(av[3]);PS=atof(av[4]);}cin>>C;b.resize(C);for(auto&c:b){int n;cin>>n;c.resize(n);for(auto&x:c){int k;cin>>k;x.resize(k);for(int&l:x)cin>>l;}}
 auto pc=[&](int i,const vector<V>&A,const vector<V>&B){double p[100],q[100];fill(p,p+100,1e9);fill(q,q+100,1e9);posc(A,p);posc(B,q);double w=0;for(int l=0;l<32;l++)if(p[l]<1e8&&q[l]<1e8)w+=fabs(p[l]-q[l]);return 260.0*inv(fl(A),fl(B))+w;};
 for(auto&c:b)shuffle(c.begin(),c.end(),R);
 double cur=0;for(int i=0;i+1<C;i++)cur+=pc(i,b[i],b[i+1]);auto best=b;double bc=cur;uniform_real_distribution<double>U(0,1);
 for(long it=0;it<IT;it++){double T=900*pow(0.004,(double)it/IT);int i=R()%C;auto o=b[i];auto&c=b[i];int m=R()%10;
  if(m<6&&c.size()>1){int x=R()%c.size(),y=R()%c.size();V t=c[x];c.erase(c.begin()+x);c.insert(c.begin()+y,t);}
  else {int x=R()%c.size();if(c[x].size()<3)continue;int k=c[x].size()-1;int u=1+R()%k,v=1+R()%k;int t=c[x][u];c[x].erase(c[x].begin()+u);c[x].insert(c[x].begin()+v,t);}
  double d=0;if(i)d+=pc(0,b[i-1],c)-pc(0,b[i-1],o);if(i+1<C)d+=pc(0,c,b[i+1])-pc(0,o,b[i+1]);
  if(d<=0||U(R)<exp(-d/T)){cur+=d;if(cur<bc-1e-6){bc=cur;best=b;}}else c=o;}
 int cr=0;for(int i=0;i+1<C;i++)cr+=inv(fl(best[i]),fl(best[i+1]));
 cout<<bc<<" "<<cr<<"\n";for(auto&c:best){cout<<c.size()<<"\n";for(auto&x:c){cout<<x.size();for(int l:x)cout<<" "<<l;cout<<"\n";}}}

// Route storylines on a chart whose titles sit in fixed rows. Simulated annealing over the height of each line in each column.
#include <bits/stdc++.h>
using namespace std;
struct Node{int c;double y;vector<int>l;};
int C,LN,NN;double LP,G,TOP,BOT;vector<Node>nd;vector<vector<int>>at;            // at[line][col] = node or -1
vector<int>a,b;vector<vector<double>>y;mt19937 R;
const double UP=158.5,DN=244.5;
double colCost(int c){double s=0;for(int i=0;i<LN;i++){if(c<a[i]||c>b[i]||at[i][c]>=0)continue;double p=y[i][c];
  for(int j=i+1;j<LN;j++)if(c>=a[j]&&c<=b[j]&&at[j][c]<0){double d=fabs(p-y[j][c]);if(d<G-.01)s+=2500+60*(G-d);}
  for(auto&n:nd)if(n.c==c){double hi=n.y-UP-G/2,lo=n.y+DN+G/2;if(p>hi+.01&&p<lo-.01)s+=2500+20*min(p-hi,lo-p);}
  if(p<TOP+G/2-8)s+=3000;if(p>BOT-G/2)s+=3000;}return s;}
double gap(int c){double s=0;static double u[32],v[32];int k=0;for(int i=0;i<LN;i++)if(a[i]<=c&&c+1<=b[i]){u[k]=y[i][c];v[k]=y[i][c+1];double d=fabs(u[k]-v[k]);s+=d+(d>1?70:0);k++;}
  for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)if((u[i]-u[j])*(v[i]-v[j])<0)s+=260;return s;}
int crossings(){int s=0;for(int c=0;c+1<C;c++)for(int i=0;i<LN;i++)for(int j=i+1;j<LN;j++)if(a[i]<=c&&c<b[i]&&a[j]<=c&&c<b[j]&&(y[i][c]-y[j][c])*(y[i][c+1]-y[j][c+1])<0)s++;return s;}
void ports(Node&n){int k=n.l.size();for(int q=0;q<k;q++)y[n.l[q]][n.c]=n.y+(q-(k-1)/2.0)*LP;}
int main(int ac,char**av){R.seed(atoi(av[1]));long IT=atol(av[2]);cin>>C>>LN>>LP>>G>>TOP>>BOT>>NN;at.assign(LN,vector<int>(C,-1));y.assign(LN,vector<double>(C,0));a.assign(LN,99);b.assign(LN,-1);
  for(int i=0;i<NN;i++){Node n;int k;cin>>n.c>>n.y>>k;n.l.resize(k);for(int&l:n.l){cin>>l;at[l][n.c]=i;a[l]=min(a[l],n.c);b[l]=max(b[l],n.c);}shuffle(n.l.begin(),n.l.end(),R);nd.push_back(n);}
  for(auto&n:nd)ports(n);for(int l=0;l<LN;l++)for(int c=a[l];c<=b[l];c++)if(at[l][c]<0)y[l][c]=y[l][c-1];
  auto part=[&](int p,int q){double s=0;for(int c=p;c<=q;c++)s+=colCost(c);for(int c=max(0,p-1);c<=min(C-2,q);c++)s+=gap(c);return s;};
  double cur=part(0,C-1),bc=cur;auto by=y;auto bn=nd;uniform_real_distribution<double>U(0,1);
  for(long it=0;it<IT;it++){double T=1500*pow(0.002,(double)it/IT);
    if(R()%4==0){Node&n=nd[R()%NN];int k=n.l.size();if(k<2)continue;auto o=n.l;double was=part(n.c,n.c);int p=R()%k,q=R()%k,t=o[p];n.l.erase(n.l.begin()+p);n.l.insert(n.l.begin()+q,t);ports(n);double d=part(n.c,n.c)-was;if(d<=0||U(R)<exp(-d/T))cur+=d;else{n.l=o;ports(n);}}
    else{int l=R()%LN,c=a[l]+R()%(b[l]-a[l]+1);if(at[l][c]>=0)continue;int p=c,q=c;int m=R()%3;if(m){while(at[l][p-1]<0&&(m==2||R()%3))p--;while(at[l][q+1]<0&&(m==2||R()%3))q++;}
      double ny;int w=R()%5;if(w==0)ny=y[l][p-1];else if(w==1)ny=y[l][q+1];else if(w==2)ny=TOP+G/2+floor(U(R)*(BOT-TOP-G)/G*2)*G/2;else if(w==3)ny=y[l][c]+((int)(R()%9)-4)*G/2;else{int j=R()%LN;if(c<a[j]||c>b[j]||j==l)continue;ny=y[j][c]+(R()%2?G:-G);}
      double was=part(p,q);vector<double>o(y[l].begin()+p,y[l].begin()+q+1);for(int i=p;i<=q;i++)y[l][i]=ny;double d=part(p,q)-was;if(d<=0||U(R)<exp(-d/T))cur+=d;else copy(o.begin(),o.end(),y[l].begin()+p);}
    if(cur<bc-1e-6){bc=cur;by=y;bn=nd;}}
  y=by;nd=bn;cout<<bc<<" "<<crossings()<<"\n";
  for(int c=0;c<C;c++){vector<pair<double,vector<int>>>v;for(auto&n:nd)if(n.c==c){auto t=n.l;t.insert(t.begin(),99);v.push_back({n.y,t});}for(int l=0;l<LN;l++)if(a[l]<=c&&c<=b[l]&&at[l][c]<0)v.push_back({y[l][c],{l}});sort(v.begin(),v.end());cout<<v.size()<<"\n";for(auto&x:v){cout<<x.second.size();for(int l:x.second)cout<<" "<<l;cout<<"\n";}}}

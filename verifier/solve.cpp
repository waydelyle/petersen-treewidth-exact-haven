#include <algorithm>
#include <bit>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
using Row=vector<int>;
using Graph=vector<set<int>>;
void require(bool ok){if(!ok)throw logic_error("construction failed");}
template<class R> void line(const R& r){bool first=true;for(int v:r){if(!first)cout<<' ';cout<<v;first=false;}cout<<'\n';}
Graph graph(int n,int k){
    Graph g(2*n);
    auto edge=[&](int x,int y){g[x].insert(y);g[y].insert(x);};
    for(int i=0;i<n;i++){
        edge(i,n+i);edge(i,(i+1)%n);edge(n+i,n+(i+k)%n);
    }
    return g;
}
// Exact eliminated-subset DP on the small calibration graph. Reach across
// eliminated vertices only to compute the next elimination cost.
Row optimum(const Graph& g){
    int N=g.size(),M=1<<N;
    Row dp(M,N),last(M,-1);dp[0]=0;
    for(int s=0;s<M;s++)for(int x=0;x<N;x++)if(!(s>>x&1)){
        int todo=1<<x,seen=todo;
        while(todo){
            int y=countr_zero(unsigned(todo));todo^=1<<y;
            for(int z:g[y])if(!(seen>>z&1)){
                seen|=1<<z;todo|=(1<<z)&s;
            }
        }
        int ns=s|(1<<x), w=max(dp[s],popcount(unsigned(seen&~ns)));
        if(w<dp[ns])dp[ns]=w,last[ns]=x;
    }
    Row p;
    for(int s=M-1;s;s^=1<<last[s])p.push_back(last[s]);
    reverse(p.begin(),p.end());require(dp.back()==4);
    return p;
}
// Make one bag per elimination, parented at its first later neighbor.
void upper(Graph g,const Row& p,int w){
    int N=p.size(),peak=0;Row rank(N);
    for(int i=0;i<N;i++)rank[p[i]]=i;
    line(p);
    for(int x:p){
        int parent=N;
        for(int y:g[x]){
            parent=min(parent,rank[y]);g[y].erase(x);
            for(int z:g[x])if(y!=z)g[y].insert(z);
        }
        peak=max(peak,int(g[x].size()));
        cout<<(parent==N?-1:parent)<<' '<<x;
        for(int y:g[x])cout<<' '<<y;
        cout<<'\n';
    }
    require(peak==w);
}
void control(const Graph& g){
    upper(g,optimum(g),4);
    vector<int> br,closed;
    for(unsigned h=0;h<1024;h++)if(popcount(h)==4){
        if(any_of(br.begin(),br.end(),[&](int b){return !(h&b);}))continue;
        int r=1023^h,best=0,halo=0;
        while(r){
            int b=r&-r,nb=b;
            do{
                b=nb&r;
                for(int x=0;x<10;x++)if(b>>x&1)for(int y:g[x])nb|=1<<y;
            }while((nb&r)!=b);
            r^=b;
            if(popcount(unsigned(b))>popcount(unsigned(best)) &&
               all_of(closed.begin(),closed.end(),[&](int c){return b&c;}))
                best=b,halo=nb;
        }
        require(best!=0);br.push_back(best);closed.push_back(halo);
    }
    cout<<"BRAMBLE "<<br.size()<<'\n';
    for(int b:br){Row s;for(int i=0;i<10;i++)if(b>>i&1)s.push_back(i);line(s);}
}
// Two complementary gaps. Go from the last outer vertex through the
// gap, and from each inner endpoint by jumps of k until the other block.
void routes(int n,int k,int a,int b){
    Row outer;
    for(int j=a+k-1;j<=b;j++)outer.push_back(j%n);
    line(outer);
    for(int i=a;i<a+k;i++){
        Row path{n+i};
        int j=i;
        do{j+=k;path.push_back(n+j%n);}while(j<b);
        line(path);
    }
}
// Enumerate every transversal of t positions through 0 via gap deficits.
void exceptions(int k,int left,int deficit,Row& pos){
    if(left==1){if(deficit<k)line(pos);return;}
    for(int d=0;d<=min(deficit,k-1);d++){
        pos.push_back(pos.back()+k-d);
        exceptions(k,left-1,deficit-d,pos);pos.pop_back();
    }
}
int main(int argc,char** argv){
    require(argc==3);
    int n=stoi(argv[1]), k=stoi(argv[2]);
    require(k>=1 && k<=100 && 2*k<n && n<=10000);
    Graph g=graph(n,k);
    bool cal=n==5 && k==2;
    int t=cal?4:2*k+2;
    cout<<"GPTW "<<n<<' '<<k<<' '<<t<<'\n';
    if(cal){control(g);return 0;}
    require(n>(t-1)*k && (k>1 || n>4));
    Row p;
    for(int i=0;i<n;i++){p.push_back(i);p.push_back(n+i);}
    reverse(p.begin(),p.end());
    upper(g,p,t);
    cout<<"HAVEN\n";
    for(int d=k;d<=n/2;d++){
        cout<<"D "<<d<<'\n';routes(n,k,0,d);routes(n,k,d,n);
    }
    cout<<"HITS\n";
    Row pos{0};
    if(n<=k*t)exceptions(k,t,k*t-n,pos);
}

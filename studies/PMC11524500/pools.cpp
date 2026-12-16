// Enumerate all 16-profile pooled tables allowed by the case and control margins.
// A score filter precedes a numerical logit fit. No arbitrary iteration failures
// are discarded. Output the pooled counts for further checking of robust CIs.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
constexpr int J=5,K=16;
const int event[J]={132,10,21,35,22};
const double OR[J]={0,1.70,1.58,1.86,1.14};
int X[K][J],n[K];
double L[K],H[K],tol;
long long first,second,third,refit,passed;
double prob(double t){return 1/(1+exp(-t));}
bool score(int j){
    double l=0,h=0;
    for(int i=0;i<K;i++) if(X[i][j]) {l+=n[i]*L[i];h+=n[i]*H[i];}
    return l<event[j]+1e-8 && h>event[j]-1e-8;
}
bool fit(){
    double b[J]={-.382},A[J][J+1];
    for(int j=1;j<J;j++)b[j]=log(OR[j]);
    for(int rep=0;rep<30;rep++){
        for(int j=0;j<J;j++){
            fill(A[j],A[j]+J,0.);A[j][J]=event[j];
        }
        for(int i=0;i<K;i++)if(n[i]){
            double eta=b[0];
            for(int j=1;j<J;j++)eta+=X[i][j]*b[j];
            double p=prob(eta), w=n[i]*p*(1-p);
            for(int j=0;j<J;j++)if(X[i][j]){
                A[j][J]-=n[i]*p;
                for(int k=0;k<J;k++)A[j][k]+=w*X[i][k];
            }
        }
        double f=0;
        for(int j=0;j<J;j++){
            if(A[j][j]<1e-9) {fprintf(stderr,"singular\n");exit(1);}
            for(int k=0;k<J;k++)if(j!=k){
                double c=A[k][j]/A[j][j];
                for(int r=j;r<=J;r++)A[k][r]-=c*A[j][r];
            }
        }
        for(int j=0;j<J;j++){
            double d=A[j][J]/A[j][j];
            b[j]+=d;f=max(f,abs(d));
        }
        if(f<1e-11){
            for(int j=1;j<J;j++)if(abs(exp(b[j])-OR[j])>tol+1e-8)return false;
            return true;
        }
    }
    fprintf(stderr,"nonconvergence\n");exit(1);
}
void rest(){
    int med=57,lab=36,n0=288;
    for(int i=4;i<K;i++){med-=X[i][3]*n[i];lab-=X[i][4]*n[i];n0-=n[i];}
    for(n[3]=0;n[3]<=min(med,lab);n[3]++){
        n[2]=med-n[3];n[1]=lab-n[3];n[0]=n0-med-lab+n[3];
        third++;
        if(!score(3)||!score(4)||!score(0))continue;
        refit++;
        if(!fit())continue;
        passed++;
        for(int i=0;i<K;i++)printf("%d%c",n[i],i==K-1?'\n':',');
    }
}
void enumerate(int i,int left){
    if(i==8){
        n[i]=left;
        if(!score(1))return;
        first++;
        enumerate(7,33-n[12]-n[13]-n[14]-n[15]);return;
    }
    if(i==4){
        n[i]=left;
        if(!score(2))return;
        second++;rest();return;
    }
    for(n[i]=0;n[i]<=left;n[i]++)enumerate(i-1,left-n[i]);
}
int main(int argc,char **argv){
    if(argc!=4)return 1;
    tol=atof(argv[1]);
    for(int i=0;i<K;i++){
        double l=atof(argv[2]),h=atof(argv[3]);
        X[i][0]=1;
        for(int j=1;j<J;j++){
            X[i][j]=(i>>(4-j))&1;
            if(X[i][j]){
                l+=log(OR[j]-tol);
                h+=log(OR[j]+tol);
            }
        }
        L[i]=prob(l);H[i]=prob(h);
    }
    enumerate(15,14);
    fprintf(stderr,"%g %lld %lld %lld %lld %lld\n",tol,first,second,third,refit,passed);
}

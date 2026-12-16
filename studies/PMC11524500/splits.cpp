// For each pooled table, enumerate the event/non-event splits recursively.
// Residualized variance limits are linear in the event counts. Use interval
// pruning only if no setting of the remaining counts could meet those limits.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
using namespace std;
using vec = array<int,16>;
vec n,y;
double A[4][16],lo[4],hi[4],c[4],mn[4][16],mx[4][16];
int X[16][5],remaining[]={132,10,21,35,22},capacity[16][5];
long long total=0,ok=0;
void visit(int i) {
    for(int k=0;k<4;k++)
        if(c[k]+mn[k][i]>hi[k]+1e-10 || c[k]+mx[k][i]<lo[k]-1e-10)return;
    int l=0,h=n[i];
    for(int j=0;j<5;j++)if(X[i][j]){
        l=max(l,remaining[j]-capacity[i][j]);
        h=min(h,remaining[j]);
    }
    if(i==0){
        if(l!=h)return;
        y[0]=l;
        int t=y[12]+y[13]+y[14]+y[15];
        printf("%d,%d",t,n[12]+n[13]+n[14]+n[15]-t);
        for(int a:n)printf(",%d",a);
        for(int a:y)printf(",%d",a);
        printf("\n");
        total++;return;
    }
    double old[4];copy(c,c+4,old);
    for(int a=l;a<=h;a++){
        y[i]=a;
        for(int j=0;j<5;j++)remaining[j]-=a*X[i][j];
        for(int k=0;k<4;k++)c[k]=old[k]+a*A[k][i];
        visit(i-1);
        for(int j=0;j<5;j++)remaining[j]+=a*X[i][j];
    }
    copy(old,old+4,c);
}
int main(){
    for(int i=0;i<16;i++){
        X[i][0]=1;
        for(int j=1;j<5;j++)X[i][j]=(i>>(4-j))&1;
    }
    while(scanf("%d",&n[0])==1){
        for(int i=1;i<16;i++)if(scanf("%d",&n[i])!=1)return 1;
        for(int k=0;k<4;k++){
            if(scanf("%lf%lf",&lo[k],&hi[k])!=2)return 1;
            for(int i=0;i<16;i++){
                if(scanf("%lf",&A[k][i])!=1)return 1;
                if(i==0 && A[k][i]!=0)return 2;
                mn[k][i]=(i?mn[k][i-1]:0)+n[i]*min(A[k][i],0.);
                mx[k][i]=(i?mx[k][i-1]:0)+n[i]*max(A[k][i],0.);
            }
        }
        for(int i=1;i<16;i++)for(int j=0;j<5;j++)capacity[i][j]=capacity[i-1][j]+n[i-1]*X[i-1][j];
        long long old=total;
        visit(15);
        ok+=(total>old);
    }
    fprintf(stderr,"pools=%lld allocations=%lld\n",ok,total);
}

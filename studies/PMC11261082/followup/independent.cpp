// Independent 2x2 enumeration. Fix a,b,c; derive d with exact integer arithmetic.
// Input: one line per contrast containing its three targets in thousandths.
// Output: two projection masks and integer splits for selected contrasts.
#include <cmath>
#include <iostream>
#include <algorithm>
#include <fstream>
using namespace std;
constexpr int N = 552;
constexpr double z = 1.959963984540054;
unsigned masks[N+1][N+1][2] = {};
int main(int argc, char **argv) {
    bool emit = argc > 1;
    int q,lo,hi,k=0;
    int wanted[N+1][N+1] = {};
    if (emit) {
        ifstream f(argv[1]);
        int y,u;
        while(f >> y >> u) wanted[y][u]=1;
    }
    if (emit) cout << "index,Y,U,a,b,c,d,printed_match\n";
    while (cin >> q >> lo >> hi) {
        unsigned bit = 1u << k++;
        for (int a=1; a<=N-3; ++a) {
            for (int b=1; b<=N-a-2; ++b) {
                // d >= (q-20)bc/(1000a), d <= N-a-b-c
                const int max_c = 1000*a*(N-a-b)/(1000*a+(q-20)*b);
                for (int c=1; c<=max_c; ++c) {
                    int d1 = ((q-20)*b*c + 1000*a - 1)/(1000*a);
                    int d2 = min(N-a-b-c,(q+20)*b*c/(1000*a));
                    for (int d=d1; d<=d2; ++d) {
                        const double logOR = log(double(a)*d) - log(double(b)*c);
                        const double v = z*sqrt(1./a+1./b+1./c+1./d);
                        const double error = max(abs(exp(logOR-v)*1000-lo),abs(exp(logOR+v)*1000-hi));
                        if (error <= 20+1e-9) {
                            bool strict = abs(1000*a*d-q*b*c)<=5*b*c && error<=5+1e-9;
                            masks[a+c][b+d][1] |= bit;
                            if (strict) masks[a+c][b+d][0] |= bit;
                            if (emit && wanted[a+c][b+d]) {
                                cout << k << ',' << a+c << ',' << b+d << ',' << a << ',' << b << ',' << c << ',' << d << ',' << strict << '\n';
                            }
                        }
                    }
                }
            }
        }
    }
    if (!emit) {
        for(int y=2;y<=N-2;++y) for(int u=2;u<=N-y;++u)
            cout << y << ' ' << u << ' ' << masks[y][u][0] << ' ' << masks[y][u][1] << '\n';
    }
}

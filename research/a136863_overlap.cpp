// Exact two-ended decimal search. Build with g++ -O3 -std=c++17.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>

using U128 = unsigned __int128;
using U64 = std::uint64_t;
using U32 = std::uint32_t;
using boost::multiprecision::cpp_int;
constexpr int D[] = {0, 1, 4, 7};
constexpr U32 base = 1000000000;
unsigned short spread[1024][100];
std::array<U32,1<<18> decode9;
bool good3[1000];
bool allowed(int d) { return d==0 || d==1 || d==4 || d==7; }

void init() {
    for (int m=0;m<1024;++m) {
        U128 bits=0;
        for(int j=0;j<10;++j) if ((m>>j)&1)
            for(int d:D) bits |= U128(1)<<(10*j+d);
        for(int i=0;i<100;++i) spread[m][i]=static_cast<unsigned short>((bits>>i)&1023);
    }
    for(U32 i=1;i<decode9.size();++i) decode9[i]=10*decode9[i>>2]+D[i&3];
    for(int i=0;i<1000;++i) good3[i]=allowed(i%10)&&allowed(i/10%10)&&allowed(i/100);
}

bool good9(U32 t) { return good3[t%1000] && good3[t/1000%1000] && good3[t/1000000]; }

struct Entry { U64 bottom; U32 quotient; int next; };
struct Search {
    int n, k, o, bottom;
    bool check_borders;
    std::array<U128,39> power{};
    std::vector<int> heads;
    std::vector<Entry> low;
    U64 highs=0, matches=0, middle_pass=0, hits=0, borders=0;

    Search(int length,int width,bool test_borders=false): n(length),k(width),o(2*k-n),bottom(n-k),
        check_borders(test_borders),
        heads(std::size_t(1)<<(2*o),-1) {
        power[0]=1;
        for(int i=1;i<=38;++i) power[i]=10*power[i-1];
    }

    void test_border(const cpp_int& w, const cpp_int& sq, const std::string& text) {
        const cpp_int B=boost::multiprecision::pow(cpp_int(10),n);
        for(std::size_t i=text.size()>std::size_t(n)?text.size()-n:0;i<text.size();++i)
            if(!allowed(text[i]-'0')) return;
        const cpp_int P=B/10, upper=(9*w+7)*(9*w+7)/(81*P);
        bool possible=false;
        for(cpp_int j=sq/P;j<=upper;++j) {
            std::string block=j.str();
            if(std::all_of(block.begin(),block.end(),[](char c){return allowed(c-'0');})) {
                possible=true;break;
            }
        }
        if(!possible) return;
        ++borders;
        std::cout<<"border candidate "<<w<<std::endl;
    }

    // s^2 = 10^level * q + valid_suffix.  Appending d at 10^level
    // fixes the next output digit and the exact new quotient.
    void lows(int level,U128 s,U128 q,U64 bottom_code,U32 key) {
        if(level==k) {
            int i=static_cast<int>(low.size());
            low.push_back({bottom_code,static_cast<U32>(q%base),heads[key]});
            heads[key]=i;
            return;
        }
        for(int j=0;j<4;++j) {
            int d=D[j];
            U128 w=q+2*d*s;
            if(!allowed(w%10)) continue;
            U128 pos=power[level];
            lows(level+1,s+d*pos,w/10+d*d*(pos/10),
                 level<bottom ? bottom_code | (U64(j)<<(2*level)) : bottom_code,
                 level>=bottom ? key | (U32(j)<<(2*(level-bottom))) : key);
        }
    }

    void join(U128 p, U32 key) {
        ++highs;
        U64 prefix_mod=static_cast<U64>((p/power[o])%base);
        for(int i=heads[key];i!=-1;i=low[i].next) {
            const Entry& e=low[i];
            ++matches;
            if(k>=9 && bottom>=9) {
                U32 last=decode9[e.bottom&((1<<18)-1)];
                U32 middle=static_cast<U32>((e.quotient+2*prefix_mod*last)%base);
                if(!good9(middle)) continue;
            }
            ++middle_pass;
            cpp_int x=p;
            for(int j=bottom-1;j>=0;--j) x=10*x+D[(e.bottom>>(2*j))&3];
            cpp_int square=x*x;
            std::string text=square.str();
            if(check_borders) {
                test_border(x,square,text);
                continue;
            }
            bool pass=true;
            for(char c:text) if(!allowed(c-'0')) {pass=false;break;}
            if(pass) {++hits;std::cout<<"solution "<<x<<" "<<square<<std::endl;}
        }
    }

    // Let P=10^(level-1). r is p^2 mod P. Bit j of mask means that
    // floor(p^2/P)+j is a possible allowed square prefix for some extension.
    void highs_rec(int level,U128 p,U128 r,unsigned mask,U32 key) {
        if(level==k) {join(p,key);return;}
        U128 P=power[level-1], nextP=power[level];
        for(int j=0;j<4;++j) {
            U128 d=D[j], p2=10*p+d;
            U128 raw_tens=10*r+2*p*d+(d*d)/10;
            unsigned delta=static_cast<unsigned>(raw_tens/P);
            unsigned choices=spread[mask][delta];
            if(!choices) continue;
            U128 r2=10*(raw_tens-P*delta)+(d*d)%10;
            unsigned width=static_cast<unsigned>((r2+p2+(5*p2+5)/9)/nextP);
            choices &= (1u<<(width+1))-1;
            if(choices) highs_rec(level+1,p2,r2,choices,
                ((key<<2)|j) & static_cast<U32>(heads.size()-1));
        }
    }

    void run() {
        auto start=std::chrono::steady_clock::now();
        lows(1,1,0,1,0);
        // For leading 1, [1,(1+7/9)^2] contains the legal integer 1.
        // For leading 4, [16,(4+7/9)^2] contains the legal integer 17.
        // For leading 7, [49,(7+7/9)^2] contains none.
        highs_rec(1,1,0,1,1);
        highs_rec(1,4,0,2,2);
        double t=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        std::cout<<"length="<<n<<" k="<<k<<" overlap="<<o<<" low="<<low.size()
                 <<" high="<<highs<<" joined="<<matches<<" middle_pass="<<middle_pass
                 <<" hits="<<hits;
        if(check_borders) std::cout<<" borders="<<borders;
        std::cout<<" seconds="<<t<<std::endl;
    }
};

int main(int argc,char**argv) {
    if(argc!=3) {
        std::cerr<<"usage: length prefix_width | --through max_length | --borders-through max_length\n";
        return 2;
    }
    if(std::string(argv[1])=="--through" || std::string(argv[1])=="--borders-through") {
        bool borders=std::string(argv[1])=="--borders-through";
        int last=std::atoi(argv[2]);
        if(last<3||last>66) return 2;
        init();
        for(int n=3;n<=last;++n) {
            int k=std::min(38,std::max(n/2+1,(3*n+2)/5));
            Search(n,k,borders).run();
        }
        return 0;
    }
    int n=std::atoi(argv[1]), k=std::atoi(argv[2]), o=2*k-n;
    if(k<2||k>38||n-k<1||n-k>31||o<1||o>13) return 2;
    init();
    Search(n,k).run();
}

#include "bits/stdc++.h"
using namespace std;
#define pb push_back
#define vi vector<int>
#define vii vector<pair<int,int>>
#define vll vector<ll>
#define FastIO ios_base::sync_with_stdio(false); cin.tie(NULL);cout.tie(NULL);
#define endl '\n' 
typedef long long ll;
typedef unsigned long long ull;
#define INF 2000000000
#define FOR(i,a,b) for(int i=a;i<b;i++)

int main()
{
    FastIO;
    int t;cin>>t;
    while(t--)
    {
        int n,m;cin>>n>>m;
        string s,t;cin>>s>>t;
        int sa=0,ta=0;
        for(int i=0;i<s.size()-1;i++){
            if(s[i]==s[i+1]) sa++;
        }
        FOR(i,0,t.size()-1){
            if(t[i]==t[i+1]) ta++;
        }
        if(sa>=2 or ta>=2) cout<<"NO\n";
        else if(s[0]==t[0]) cout<<"No\n";
        else cout<<"Yes\n";
    }
}
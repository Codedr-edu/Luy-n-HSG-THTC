#include <bits/stdc++.h>

using namespace std;
int a[200008];
int b[200008];
map <int, set<int>> m_a,m_b;
set<int> s_a,s_b;

int main(){
    freopen("MAGIC.INP","r",stdin);
    freopen("MAGIC.OUT","w",stdout);
    int n;
    cin >> n;
    for(int i=1;i<=n;i++){
        cin >> a[i];
        s_a.insert(a[i]);
        m_a[i] = s_a;
    }
    for(int i=1;i<=n;i++){
        cin >> b[i];
        s_b.insert(b[i]);
        m_b[i] = s_b;
    }
    int t;
    int q1;
    int q2;
    cin >> t;
    for(int i=0;i<t;i++){
        cin >> q1 >> q2;
        //for(auto v:m_a[q1]){cout << v << " ";}
        //cout << endl;
        //for(auto v:m_b[q2]){cout << v << " ";}
        //cout << endl;
        if(m_a[q1] == m_b[q2]){
            cout << "YES" << endl;
        } else {
            cout << "NO" << endl;
        }
    }
    return 0;
}

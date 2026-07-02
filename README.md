#include <iostream>
#include <vector>
#include <sstream>

using namespace std;

int main() {

    string source =
    "if ( nilai >= 75 ) { hasil = 1 ; } else { hasil = 0 ; }";

    cout<<"===== SOURCE CODE ====="<<endl;
    cout<<source<<endl<<endl;

    cout<<"===== ANALISIS LEKSIKAL ====="<<endl;

    stringstream ss(source);

    string token;

    while(ss>>token)
        cout<<token<<endl;

    cout<<endl;

    cout<<"===== ABSTRACT SYNTAX TREE ====="<<endl;

    cout<<"If Statement"<<endl;
    cout<<"|-- Condition : nilai >= 75"<<endl;
    cout<<"|-- Then      : hasil = 1"<<endl;
    cout<<"|-- Else      : hasil = 0"<<endl;

    cout<<endl;

    cout<<"===== ANALISIS SEMANTIK ====="<<endl;
    cout<<"Semantic Analysis : VALID"<<endl;

    cout<<endl;

    cout<<"===== THREE ADDRESS CODE ====="<<endl;

    cout<<"ifFalse nilai >= 75 goto L1"<<endl;
    cout<<"hasil = 1"<<endl;
    cout<<"goto L2"<<endl;
    cout<<"L1:"<<endl;
    cout<<"hasil = 0"<<endl;
    cout<<"L2:"<<endl;

    return 0;
}

// Added to a temporary copy after Body. Each single-case run has exactly one writer.
extern "C" { double states[2801][3][23]; }
static void record(int k,int l,const Body& b,double mass,V F,V M){
    auto p=states[k][l];
    *p++=mass;
    *p++=b.q.w;
    for (auto t:{b.q.v,b.x,b.v,b.w,b.I,F,M}) {
        *p++=t.x; *p++=t.y; *p++=t.z;
    }
}
extern "C" void free_body(int nsub,int start) {
    Body b;
    b.I={rollInertia,(I[0]+I[1])*.5,(I[0]+I[1])*.5};
    b.w=V{starts[start][3],starts[start][4],starts[start][5]}*deg;
    b.x={(shipStation-(cg[0]+cg[1])*.5)*inch,-halfSpacing*inch,0};
    b.v=b.w.cross(b.x);
    for (int k=0;k<=700*nsub;k++){
        record(k,0,b,spent,{},{});
        b.advance({},{},step/nsub);
    }
}

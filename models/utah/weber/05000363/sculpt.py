#!/usr/bin/env python3
"""Ogden Union Station (Boundary Increase) (2501 Wall Ave., Ogden).
Evidence: Union Station (boundary increase): 384 ft long x ~88 ft wide, pink-buff Ogden brick, Boise sandstone accents, terra-cotta roof, grand lobby 56-ft ceiling, two round-arched gabled entry porches with Corinthian columns on east facade, seven pairs of arched second-level windows with marble medallions, two-story north/south wings. Photo p.1 viewed (east front, UNION STATION sign).
MATCH: Named 'Union Station' candidate 4.3 m, score 48.7, margin 13.7; accepted but DUPLICATE GERS with 71000867 (same station, boundary increase) and trace is merged/oversize (197 m N-S incl. platforms/annex vs documented 117 m station) - model is the documented station sub-volume only, not the full trace; identity_held for duplicate/merged trace.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="05000363"; NAME='Ogden Union Station (Boundary Increase)'; GERS="62a0bed8-0c8d-4256-bc11-f7815e5d75ed"
ANG=0; EAVE=11; TOTAL=17
WALL=[0.78, 0.62, 0.5, 1]; ROOF=[0.45, 0.3, 0.24, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.97962073, 41.22087341)
FOOTPRINTS=[
 {'gersId': '62a0bed8-0c8d-4256-bc11-f7815e5d75ed', 'version': 6, 'outline': [[-111.9797925, 41.2202871], [-111.9797927, 41.2202799], [-111.9796495, 41.2202784], [-111.9796495, 41.2202827], [-111.9796133, 41.2202824], [-111.9796133, 41.2202864], [-111.9795606, 41.220286], [-111.9795603, 41.2203052], [-111.9795496, 41.2203051], [-111.9795492, 41.2203406], [-111.979549, 41.2203536], [-111.9795489, 41.2203644], [-111.9795484, 41.220402], [-111.9795561, 41.220402], [-111.9795558, 41.2204271], [-111.9796066, 41.2204274], [-111.9796051, 41.2205551], [-111.9796048, 41.2205795], [-111.9796046, 41.2205938], [-111.9795644, 41.2205936], [-111.9795642, 41.2206113], [-111.9795569, 41.2206112], [-111.9795563, 41.2206613], [-111.9795371, 41.2206611], [-111.9795369, 41.220672], [-111.9795364, 41.2207094], [-111.9795537, 41.2207095], [-111.9795518, 41.2208361], [-111.9795341, 41.2208359], [-111.9795333, 41.2208862], [-111.9795483, 41.2208864], [-111.9795474, 41.2209363], [-111.9795523, 41.2209364], [-111.9795518, 41.2209575], [-111.9795922, 41.220958], [-111.9795921, 41.2209639], [-111.9795925, 41.2209685], [-111.9795896, 41.2210718], [-111.9795876, 41.2211579], [-111.97954, 41.2211573], [-111.9795395, 41.2211786], [-111.9795336, 41.2211785], [-111.9795311, 41.2212783], [-111.9795368, 41.2212784], [-111.9795364, 41.2212912], [-111.9795189, 41.2212909], [-111.9795168, 41.2213696], [-111.9794994, 41.2213693], [-111.9794983, 41.2214099], [-111.9794893, 41.2217387], [-111.979487, 41.2218246], [-111.9795269, 41.2218651], [-111.9797089, 41.2218681], [-111.9797032, 41.2220617], [-111.9798522, 41.2220641], [-111.9798593, 41.2218238], [-111.9797087, 41.2218213], [-111.97971, 41.2217757], [-111.9799203, 41.2217791], [-111.9799597, 41.2204254], [-111.9798462, 41.2204235], [-111.9798468, 41.2204034], [-111.9798529, 41.2204035], [-111.9798554, 41.2203072], [-111.9798509, 41.2203072], [-111.9798513, 41.2202878], [-111.9797925, 41.2202871]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000430000006e179aebb4fe5bc0871d215e329c444003d770ecb4fe5bc0ab3bbb21329c4440bc02d193b2fe5bc0f2012615329c4440bc02d193b2fe5bc0f22f3839329c4440818efbfbb1fe5bc034f1b336329c4440818efbfbb1fe5bc075e04158329c4440cf5cf11eb1fe5bc022e2e654329c4440703daf1db1fe5bc0c291f6f5329c4440d533cef0b0fe5bc02dd21ff5329c4440abb420efb0fe5bc0927deb1e349c444017f549eeb0fe5bc027c7f88b349c44404c95deedb0fe5bc0f19991e6349c444058b6c5ebb0fe5bc08bfcfa21369c44403a86110cb1fe5bc08bfcfa21369c4440db66cf0ab1fe5bc079d388f4369c4440877ce1dfb1fe5bc037120df7369c4440abdf96d9b1fe5bc0a6bb46263b9c44404cc054d8b1fe5bc08255f5f23b9c4440b7007ed7b1fe5bc0a659ea6a3c9c4440db94e12eb1fe5bc07cda3c693c9c444046d50a2eb1fe5bc06450b7fd3c9c44408e846c0fb1fe5bc0cf90e0fc3c9c4440cf45e80cb1fe5bc0167f25a13e9c4440ff6d60bcb0fe5bc0ecff779f3e9c44406aae89bbb0fe5bc04b92e7fa3e9c444076cf70b9b0fe5bc0bb75a334409c4440408b0002b1fe5bc050357a35409c44403a6f08fab0fe5bc05aa3795b449c44404634cbafb0fe5bc03024cc59449c4440f33570acb0fe5bc0a191beff459c44408e565aebb0fe5bc0ca106c01469c444070f893e7b0fe5bc0e77f03a4479c44402e4e21fcb0fe5bc07c3fdaa4479c44403a6f08fab0fe5bc02827da55489c4440ab9a7ba3b1fe5bc011e50b5a489c4440e13a10a3b1fe5bc05e0c8a8b489c44400ababda4b1fe5bc01c7920b2489c44401ce09398b1fe5bc0af88ab144c9c44404c643090b1fe5bc043e0ede64e9c4440ed478ac8b0fe5bc0c662e5e14e9c4440f96871c6b0fe5bc09cc992944f9c44405255b2adb0fe5bc0070abc934f9c44408efa35a3b0fe5bc041e8ead8529c4440a04e1ebbb0fe5bc0d6a7c1d9529c444076cf70b9b0fe5bc041722145539c444017540a70b0fe5bc082339d42539c44407c783b67b0fe5bc0102accd6559c4440e75c401eb0fe5bc051eb47d4559c4440353fa319b0fe5bc05cc1db28579c44400b92e3f3affe5bc0f86008ef619c4440dcf63deaaffe5bc061399dbf649c444058439891b0fe5bc0d84f5a13669c44406946f58cb3fe5bc049c3842c669c444057f20c75b3fe5bc0da988d846c9c4440797a00e6b5fe5bc0ce8eaf986c9c44409d0bc803b6fe5bc0bb3ce7b8649c4440d4861e8cb3fe5bc03287eea3649c44401b649291b3fe5bc015466925639c4440f04ba203b7fe5bc0d9b7ee41639c444078b9e3a8b7fe5bc0971a46e6369c44400807d6ccb5fe5bc08be255d6369c4440c7455acfb5fe5bc0af76b92d369c44400219f0e8b5fe5bc04436902e369c4440c7736cf3b5fe5bc06389bd06339c4440329d8ce0b5fe5bc06389bd06339c44405c1c3ae2b5fe5bc0995a0064329c44406e179aebb4fe5bc0871d215e329c4440",-111.97962073,41.22087341)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut12_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut12_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def gambrel(u0,u1,v0,v1,eave,mid,ridge,axis="v"):
        # two-slope gambrel: steep lower planes + shallow upper planes, gable ends
        if axis=="v":
            um=(u0+u1)/2; iu=(u1-u0)*0.22
            for (ua,ub,ha,hb) in ((u0,u0+iu,eave,mid),(u0+iu,um,mid,ridge),(um,u1-iu,ridge,mid),(u1-iu,u1,mid,eave)):
                s.B.roof_quad("roof",(s.T(ua,v0-0.4),ha),(s.T(ub,v0-0.4),hb),(s.T(ub,v1+0.4),hb),(s.T(ua,v1+0.4),ha)) if False else None
                # panelized along v
                n=max(1,int((v1-v0)/2.2))
                for i in range(n):
                    va=v0-0.4+(v1-v0+0.8)*i/n; vb=v0-0.4+(v1-v0+0.8)*(i+1)/n
                    s.B.roof_quad("roof",(s.T(ua,va),ha),(s.T(ua,vb),ha),(s.T(ub,vb),hb),(s.T(ub,va),hb))
            for v in (v0,v1):
                from sculpt_lib import P as _P
                s.B.g.triangle("wall",_P(s.T(u0,v),eave),_P(s.T(u1,v),eave),_P(s.T(um,v),ridge))
        else:
            raise ValueError(axis)
    def mansard(u0,u1,v0,v1,eave,top):
        s.roof_hip(u0,u1,v0,v1,eave,top,inset=min(u1-u0,v1-v0)*0.30,over=0.45)
        s.box(u0+(u1-u0)*0.30,u1-(u1-u0)*0.30,v0+(v1-v0)*0.30,v1-(v1-v0)*0.30,top-0.18,top+0.12,mat='roof')

    # panelized large roof planes (identical geometry, subdivided for painter sorting)
    from sculpt_lib import P as _P
    def _quad(mat,a,b,c,d):
        n=max(1,int(max(math.dist(a,b),math.dist(d,c))/2.4)); m=max(1,int(max(math.dist(a,d),math.dist(b,c))/2.4))
        def mix(i,j):
            p=[a[k]*(1-i/n)*(1-j/m)+b[k]*(i/n)*(1-j/m)+c[k]*(i/n)*(j/m)+d[k]*(1-i/n)*(j/m) for k in range(3)]
            x,y=T(p[0],p[1]); return [x,p[2],-y]
        for i in range(n):
            for j in range(m): s.B.g.quad(mat,mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1),u=3,v=2)
    def _tri(mat,a,b,c):
        n=max(1,int(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/2.4))
        def mix(i,j):
            p=[(a[k]*(n-i-j)+b[k]*i+c[k]*j)/n for k in range(3)]; x,y=T(p[0],p[1]); return [x,p[2],-y]
        for i in range(n):
            for j in range(n-i):
                s.B.g.triangle(mat,mix(i,j),mix(i+1,j),mix(i,j+1))
                if i+j<n-1: s.B.g.triangle(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1))
    def _gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gable="wall"):
        u0-=over; u1+=over; v0-=over; v1+=over
        if axis=="u":
            vm=(v0+v1)/2
            _quad(mat,(u0,v0,eave),(u1,v0,eave),(u1,vm,ridge),(u0,vm,ridge))
            _quad(mat,(u1,v1,eave),(u0,v1,eave),(u0,vm,ridge),(u1,vm,ridge))
            for u in (u0+over,u1-over): _tri(gable,(u,v0+over,eave),(u,v1-over,eave),(u,vm,ridge))
        else:
            um=(u0+u1)/2
            _quad(mat,(u1,v0,eave),(u1,v1,eave),(um,v1,ridge),(um,v0,ridge))
            _quad(mat,(u0,v1,eave),(u0,v0,eave),(um,v0,ridge),(um,v1,ridge))
            for v in (v0+over,v1-over): _tri(gable,(u0+over,v,eave),(u1-over,v,eave),(um,v,ridge))
    def _hip(u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat="roof"):
        u0-=over; u1+=over; v0-=over; v1+=over
        if (u1-u0)>=(v1-v0):
            vm=(v0+v1)/2; a,b=u0+inset,u1-inset
            _quad(mat,(u0,v0,eave),(u1,v0,eave),(b,vm,ridge),(a,vm,ridge))
            _quad(mat,(u1,v1,eave),(u0,v1,eave),(a,vm,ridge),(b,vm,ridge))
            _tri(mat,(u1,v0,eave),(u1,v1,eave),(b,vm,ridge)); _tri(mat,(u0,v1,eave),(u0,v0,eave),(a,vm,ridge))
        else:
            um=(u0+u1)/2; a,b=v0+inset,v1-inset
            _quad(mat,(u1,v0,eave),(u1,v1,eave),(um,b,ridge),(um,a,ridge))
            _quad(mat,(u0,v1,eave),(u0,v0,eave),(um,a,ridge),(um,b,ridge))
            _tri(mat,(u0,v1,eave),(u1,v1,eave),(um,b,ridge)); _tri(mat,(u1,v0,eave),(u0,v0,eave),(um,a,ridge))
    _orig_box=s.box
    def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
        if mat=="roof" and max(abs(u1-u0),abs(v1-v0))>7:
            nu=max(1,int(abs(u1-u0)/4)); nv=max(1,int(abs(v1-v0)/4))
            for i in range(nu):
                for j in range(nv):
                    _orig_box(u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu,v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv,h0,h1,mat=mat)
        else: _orig_box(u0,u1,v0,v1,h0,h1,mat=mat)
    s.roof_gable=_gable; s.roof_hip=_hip; s.box=_box
    # Stage 5 fix: documented 117x26.8 m station sub-volume on merged/duplicate
    # trace; twin arched porches + 7 paired arched windows at full scale.
    a,b,c,d = CU-13.0,CU+13.8,V0+28,V0+145
    s.box(a-0.6,b+0.6,c-0.6,d+0.6,0,0.7,mat='trim')
    s.walls(a,b,c,d,0.7,9.8)
    s.roof_gable(a,b,c,d,9.8,13.2,axis='v',over=0.7)
    s.walls(a-2.0,b+2.0,CV-17,CV+17,0.7,13.2)  # grand lobby, taller central volume
    s.roof_gable(a-2.0,b+2.0,CV-17,CV+17,13.2,16.4,axis='v',over=0.7)
    for v in (CV-9,CV+9):  # round-arched gabled entry porches, east facade
        s.box(b,b+3.6,v-3.6,v+3.6,0.7,1.1,mat='trim')
        for dv in (-3.2,-1.1,1.1,3.2): s.column(b+3.1,v+dv,1.1,6.4,r=0.34)  # Corinthian columns
        s.roof_gable(b-0.4,b+3.9,v-4.0,v+4.0,6.4,9.0,axis='u',over=0.3)
        _tri('trim',(b+3.9,v-4.0,6.4),(b+3.9,v+4.0,6.4),(b+3.9,v,9.0))
        W(((b,v-3.6),(b,v+3.6)),[0.5],4.6,1.1,6.2,'arch')
        W(((b+3.6,v-3.6),(b+3.6,v+3.6)),[0.5],4.2,1.1,6.0,'arch')
        s.steps(((b+3.6,v-3.6),(b+3.6,v+3.6)),0.5,w=4.6,top=1.1,n=3)
    for i in range(7):  # seven PAIRS of arched upper windows + medallions
        vc=c+11+i*15.8
        for dv in (-1.7,1.7):
            t=(vc+dv-c)/(d-c)
            W(((b,c),(b,d)),[t],1.5,6.9,9.5,'arch'); W(((a,d),(a,c)),[1-t],1.5,6.9,9.5,'arch')
        W(((b,c),(b,d)),[(vc-c)/(d-c)],1.6,2.0,5.3,'arch'); W(((a,d),(a,c)),[1-(vc-c)/(d-c)],1.6,2.0,5.3,'arch')
        if i<6: W(((b,c),(b,d)),[(vc+7.9-c)/(d-c)],0.95,7.9,8.9,'disc')
    W(((a,c),(b,c)),[0.32,0.68],1.8,2.0,5.6,'arch'); W(((a,c),(b,c)),[0.32,0.68],1.8,6.9,9.5,'arch')
    W(((b,d),(a,d)),[0.32,0.68],1.8,2.0,5.6,'arch'); W(((b,d),(a,d)),[0.32,0.68],1.8,6.9,9.5,'arch')
    s.band(a,b,c,d,9.3,9.8,mat='trim',off=0.14); s.band(a-2.0,b+2.0,CV-17,CV+17,12.6,13.2,mat='trim',off=0.14)
    s.band(a,b,c,d,6.2,6.6,mat='trim',off=0.1)
    s.box(CU-8,CU+8,CV-0.5,CV+0.5,15.5,16.5,mat='trim')  # roof sign band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11 m, total 17 m from Section 7/photos scale vs footprint; Overture height 4.024937629699707 floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()

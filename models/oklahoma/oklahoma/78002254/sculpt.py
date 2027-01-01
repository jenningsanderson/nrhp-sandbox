#!/usr/bin/env python3
"""Union Depot (78002254), 300 7th St., SW, Oklahoma City.
Evidence: 1930-31 Union Depot, stone Spanish-influenced station, arched portico+tower, 70x70ft main lobby vaulted 20ft, 50000sqft, 11000sqft baggage wing, rock garden. Overture name 'Union Station'.
MATCH: chosen GERS 127ed0a4-1c05-4258-be91-afb0cb9a2850 v2, score 104.6, dist 0.0m, area 4930m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.58 'Union Station'"], margin 104.6 over next candidate. awaiting judge; complex footprint modelled as prism
Frame: u axis -0.1deg from east, model 109.9x75.6m centred (-0.7,-3.8) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002254"; NAME='Union Depot'; GERS="127ed0a4-1c05-4258-be91-afb0cb9a2850"
ANG=-0.11; EAVE=13.5; TOTAL=26.0; W=109.94; D=75.57; CU=-0.74; CV=-3.79
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.58, 0.36, 0.28, 1]; ACCENT=[0.45, 0.42, 0.4, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51862591,35.45739129)
FOOTPRINTS=[{'gersId': '127ed0a4-1c05-4258-be91-afb0cb9a2850', 'version': 2, 'outline': [[-97.5189532, 35.457673], [-97.5190131, 35.457673], [-97.5190134, 35.4575374], [-97.5188858, 35.4575372], [-97.5188859, 35.4575026], [-97.5188523, 35.4575025], [-97.5188524, 35.4574443], [-97.5189307, 35.4574444], [-97.518931, 35.4573264], [-97.5188514, 35.4573263], [-97.5188513, 35.4573855], [-97.5187335, 35.4573853], [-97.5187338, 35.4572161], [-97.519047, 35.4572166], [-97.5190466, 35.4574029], [-97.5192403, 35.4574032], [-97.519241, 35.4570895], [-97.5185998, 35.4570885], [-97.5186, 35.4570151], [-97.5184964, 35.457015], [-97.5184962, 35.4570861], [-97.5180286, 35.4570854], [-97.5180279, 35.457409], [-97.5182356, 35.4574093], [-97.518236, 35.4572354], [-97.518236, 35.457219], [-97.5185256, 35.4572194], [-97.5185253, 35.4573207], [-97.51832, 35.4573204], [-97.5183197, 35.4574512], [-97.5183823, 35.4574513], [-97.5183821, 35.4575184], [-97.5184132, 35.4575184], [-97.5184131, 35.4575417], [-97.5182674, 35.4575414], [-97.5182671, 35.4576753], [-97.5183112, 35.4576754], [-97.5183111, 35.4576983], [-97.5189532, 35.4576993], [-97.5189532, 35.457673]]}]
OUTLINE_UV=[[-29.74, 31.08], [-35.17, 31.07], [-35.17, 16.08], [-23.6, 16.08], [-23.6, 12.26], [-20.55, 12.25], [-20.55, 5.82], [-27.65, 5.82], [-27.65, -7.23], [-20.43, -7.22], [-20.44, -0.68], [-9.75, -0.68], [-9.75, -19.38], [-38.15, -19.38], [-38.15, 1.21], [-55.71, 1.21], [-55.71, -33.47], [2.43, -33.47], [2.43, -41.58], [11.82, -41.57], [11.83, -33.71], [54.23, -33.71], [54.22, 2.06], [35.39, 2.06], [35.39, -17.16], [35.39, -18.98], [9.13, -18.98], [9.14, -7.79], [27.75, -7.78], [27.75, 6.68], [22.08, 6.68], [22.08, 14.09], [19.26, 14.09], [19.27, 16.66], [32.48, 16.66], [32.48, 31.46], [28.48, 31.46], [28.48, 33.99], [-29.74, 33.99]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000028000000e4897b87366158c090a1630795ba414084acb882376158c090a1630795ba4140e4cbfa83376158c033d9e49590ba4140f756c96c356158c0095a379490ba4140c1b6346d356158c0e06af8718fba414015fd46e0346158c04bab21718fba4140df5cb2e0346158c0ed1eea888dba4140fc581c29366158c082dec0898dba41405b785e2a366158c078cce5ab89ba4140f79e80dc346158c0e30c0fab89ba41402c3f15dc346158c01215aa9b8bba4140bc75feed326158c0e895fc998bba41401c9540ef326158c0325aa20e86ba41409085e810386158c01b18d41286ba414066063b0f386158c03b4ca02d8cba4140fad0aa3b3b6158c0fa8a24308cba4140826f9a3e3b6158c029eca2e881ba4140942d37bd306158c058703fe081ba414029ed0dbe306158c09b2386787fba41400046860b2f6158c00664af777fba41406b86af0a2f6158c0647a1dcc81ba414021d96d61276158c0523d3ec681ba4140993a7e5e276158c0b2f2cb608cba4140de67a6c52a6158c0713150638cba414008e753c72a6158c068c988b086ba414008e753c72a6158c00f0ef62686ba4140e288ff852f6158c0620c512a86ba41408269bd842f6158c05424157c89ba41403737a6272c6158c096e5907989ba4140d81764262c6158c00bc2cbc28dba4140d154f42c2d6158c0a081a2c38dba41403c951d2c2d6158c0bca882f68fba414024f48eae2d6158c0bca882f68fba41405a9423ae2d6158c03307f7b990ba41404f65074b2b6158c074c872b790ba4140f045c5492b6158c0efd7ae1a95ba4140a249bd022c6158c08497851b95ba4140d8e951022c6158c0a7f79edb95ba4140e4897b87366158c0787302e495ba4140e4897b87366158c090a1630795ba4140",-97.51862591,35.45739129)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.prism(OUTLINE_UV,0,EAVE,cap='roof')
    # STAGE2
    bays(s,F,16,2.2,1.4,7.4,'arch'); bays(s,Bk,16,2.2,1.4,7.4,'arch'); bays(s,Lf,10,2.2,1.4,7.4,'arch'); bays(s,Rt,10,2.2,1.4,7.4,'arch')
    for lv in (8.6,): bays(s,F,16,1.6,lv,lv+2.6); bays(s,Bk,16,1.6,lv,lv+2.6)
    # STAGE3
    s.walls(CU-4.6,CU+4.6,CV-4.6,CV+4.6,EAVE,22.4); s.pyramid(CU,CV,5.6,5.6,22.4,26.2)
    bays(s,((CU-4.6,CV+4.6),(CU+4.6,CV+4.6)),2,1.5,15.5,20.5,'arch'); s.win(((CU-4.6,CV+4.6),(CU+4.6,CV+4.6)),0.5,1.7,19.8,21.6,'disc')
    s.box(CU-13,CU+13,V1-1,V1+3.4,0,7.6,mat='wall'); bays(s,((CU-13,V1+3.4),(CU+13,V1+3.4)),7,2.4,1.0,6.4,'arch')
    s.roof_hip(CU-13,CU+13,V1-1,V1+3.4,7.6,9.6,3.0,over=0.4)
    s.steps(F,0.5,w=12,top=0.8,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.38, 0.62):  # documented porch/portico columns
        _p = _pt(_t, 1.45); s.column(_p[0], _p[1], 0, min(3.1, EAVE - 0.4), 0.14, mat='trim')
    _pa, _pb = _pt(0.33, 0.0), _pt(0.67, 1.75)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.1, EAVE - 0.4), min(3.38, EAVE - 0.12), mat='roof')  # porch/portico roof
    s.seg(*_sub(0.33, 0.67, 1.75), min(2.72, EAVE - 0.78), min(3.1, EAVE - 0.4), mat='trim', off=0.08)  # entablature/pediment band
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

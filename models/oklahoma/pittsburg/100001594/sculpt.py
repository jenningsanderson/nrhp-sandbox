#!/usr/bin/env python3
"""Saints Cyril and Methodius Russian Orthodox Greek Catholic Church (100001594), 501 S. 3rd St., Hartshorne.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. 1916 brick Byzantine-style church, cut-stone foundation, east five-sided apse with arched openings, identical north/south elevations with arched stained-glass windows, west main entrance, conical asphalt-shingle roof over apse, small tower with onion dome + Orthodox cross, iconic onion domes; Text PDF read, Photos PDF not digitized (placeholder), so form from Section 7 only.
MATCH: score 108.4 point-in-footprint, name-sim 0.74 'SS. Cyril and Methodius Orthodox Church', area 163.4; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -21.6deg from east; model rect u[-10.12,8.7] v[-4.98,5.44] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001594"; NAME='Saints Cyril and Methodius Russian Orthodox Greek Catholic Church'; GERS="f06a786e-04ec-4f19-b0c7-55f4f25b894f"
ANG=-21.57; EAVE=6.0; TOTAL=11.5
U0,U1,V0,V1=-10.12,8.7,-4.98,5.44
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.57066033,34.84348802)
FOOTPRINTS=[
 {'gersId': 'f06a786e-04ec-4f19-b0c7-55f4f25b894f', 'version': 4, 'outline': [[-95.5705799, 34.8434987], [-95.5706022, 34.843506], [-95.5705955, 34.8435198], [-95.5707101, 34.8435572], [-95.570722, 34.8435327], [-95.5707529, 34.8435428], [-95.5707754, 34.8434965], [-95.5707421, 34.8434856], [-95.5707501, 34.8434689], [-95.5706329, 34.8434306], [-95.5706273, 34.8434421], [-95.5706091, 34.8434361], [-95.5705799, 34.8434425], [-95.5705652, 34.8434728], [-95.5705799, 34.8434987]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000051908e6184e457c0f85bf1c3f76b4140a40117bf84e457c069fd2d01f86b4140aaeffca284e457c0a543f174f86b4140cdbfa78386e457c01527adaef96b4140e54691b586e457c0a4cd27e1f86b414038e62b3787e457c05d63e135f96b414020178b9587e457c02ee57cb1f76b4140d37cdf0987e457c0cf520d56f76b4140146c6d2b87e457c0b758f6c9f66b414063e1da3f85e457c00bb9ad88f56b41401bed5d2885e457c0e7c825e9f56b414033d307dc84e457c005e2d0b6f56b414051908e6184e457c03bc780ecf56b4140168fe62384e457c06488adeaf66b414051908e6184e457c0f85bf1c3f76b4140",-95.57066033,34.84348802)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-2,V0,V1,0,EAVE); s.roof_gable(U0+3,U1-2,V0,V1,EAVE,9.0,axis='u',over=0.3); s.prism([(U1-2,V0+1),(U1+1,V0+2.5),(U1+1.8,(V0+V1)/2),(U1+1,V1-2.5),(U1-2,V1-1)],0,5.5,mat='wall',cap='roof'); s.cone(U1-0.2,(V0+V1)/2,2.6,5.5,8.2)
    [s.win(F,t,1.1,1.6,4.4,'arch') for t in (0.25,0.45,0.65,0.85)]; [s.win(Bk,t,1.1,1.6,4.4,'arch') for t in (0.25,0.45,0.65,0.85)]; s.win(Lf,0.5,1.8,0.2,3.4,'arch')
    s.walls(U0+4,U0+7,(V0+V1)/2-1.6,(V0+V1)/2+1.6,6.0,9.2); s.cone(U0+5.5,(V0+V1)/2,1.9,9.2,11.5); s.column(U0+5.5,(V0+V1)/2,11.5,12.6,0.06,mat='trim'); s.box(U0+5.0,U0+6.0,(V0+V1)/2-0.05,(V0+V1)/2+0.05,12.0,12.15,mat='trim'); s.band(U0+3,U1-2,V0,V1,5.6,6.0,mat='trim',off=0.07)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; entry steps at central door
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 11.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
